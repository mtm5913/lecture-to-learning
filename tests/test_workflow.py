import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app'))
import core

ROOT=Path(__file__).resolve().parents[1]

def fixture():
    text=(ROOT/'fixtures/lecture-script.md').read_text(encoding='utf-8')
    text='## '+text.split('\n## ',1)[1]
    return {'title':'Synthetic lecture','origin':'fixtures/lecture-script.md','permission':'AI-authored synthetic project fixture','timing':'illustrative',
            'permitted':True,'text':text.split('Revision note,')[0].strip()}

class Workflow(unittest.TestCase):
    def setUp(self):
        self.db=core.connect(':memory:');core.init(self.db)
        self.ws,self.token=core.new_workspace(self.db)
        self.sid=core.import_source(self.db,self.ws,fixture())['id']
    def tearDown(self): self.db.close()
    def draft(self): return core.make_draft(self.db,self.ws,self.sid,'guide')['id']
    def approve(self,d): return core.review(self.db,self.ws,d,{'action':'approve','checked':True,'note':'Inspected fixture claims and source passages.'})
    def test_import_permission_and_deduplication(self):
        p=fixture();p['permitted']=False
        with self.assertRaises(ValueError):core.import_source(self.db,self.ws,p)
        p['permitted']=True;p['text']=p['text'].replace('\n','\r\n')
        self.assertTrue(core.import_source(self.db,self.ws,p)['duplicate'])
        self.assertEqual(len(core.snapshot(self.db,self.ws)['sources']),1)
    def test_workspace_isolation(self):
        other,_=core.new_workspace(self.db)
        with self.assertRaises(LookupError):core.owned_source(self.db,other,self.sid)
        self.assertFalse(core.authorize(self.db,self.ws,'invalid'))
        self.assertTrue(core.authorize(self.db,self.ws,self.token))
    def test_concise_learning_points_keep_citations_and_qualifications(self):
        d=self.draft();snap=core.snapshot(self.db,self.ws)
        draft=snap['drafts'][0];ps={p['pid']:p for p in snap['sources'][0]['passages']}
        self.assertEqual(len(draft['content']),5)
        for c in draft['content']:
            self.assertIn(c['citation'],ps)
            self.assertLess(len(c['text']),len(ps[c['citation']]['text']))
            self.assertNotIn('Good afternoon',c['text'])
        accuracy=next(c for c in draft['content'] if c['citation']=='p05')
        self.assertIn('does not guarantee',accuracy['text'])
        self.assertIn('does not mean every confident memory is false',accuracy['text'])
    def test_draft_and_return_are_hidden(self):
        d=self.draft();self.assertEqual(core.library(self.db,self.ws)['items'],[])
        core.review(self.db,self.ws,d,{'action':'return','note':'Please verify the source.'})
        self.assertEqual(core.library(self.db,self.ws)['items'],[])
    def test_teacher_can_approve_own_import(self):
        d=self.draft()
        with self.assertRaises(ValueError):core.review(self.db,self.ws,d,{'action':'approve','note':'checked'})
        self.approve(d)
        self.assertEqual(len(core.library(self.db,self.ws)['items']),1)
    def test_transcript_change_withdraws_published_and_blocks_stale_approval(self):
        d=self.draft();self.approve(d)
        p=fixture();p['text']=p['text'].replace('your old password','your previous password')
        p['version']=1;core.revise(self.db,self.ws,self.sid,p)
        self.assertEqual(core.library(self.db,self.ws)['items'],[])
        with self.assertRaises(ValueError):self.approve(d)
        self.assertEqual(len(core.passages(self.db,self.sid,1)),6)
        self.approve(self.draft());self.assertEqual(core.library(self.db,self.ws)['items'][0]['version'],2)
    def test_filters_and_gap(self):
        self.approve(self.draft())
        self.assertEqual(len(core.library(self.db,self.ws,source=self.sid,version=1)['items']),1)
        self.assertEqual(core.library(self.db,self.ws,version=2)['items'],[])
        self.assertTrue(core.library(self.db,self.ws,query='photosynthesis')['gap'])
    def test_two_formats_and_supersession(self):
        d=self.draft();self.approve(d);self.approve(self.draft())
        self.assertEqual(len(core.library(self.db,self.ws)['items']),1)
        q=core.make_draft(self.db,self.ws,self.sid,'questions')['id'];self.approve(q)
        self.assertEqual(len(core.library(self.db,self.ws)['items']),2)
    def test_concurrent_revision_rejected(self):
        p=fixture();p['version']=0
        with self.assertRaises(ValueError):core.revise(self.db,self.ws,self.sid,p)
    def test_questions_are_distinct_and_concept_specific(self):
        did=core.make_draft(self.db,self.ws,self.sid,'questions')['id']
        content=json.loads(core.draft_row(self.db,self.ws,did)['content'])
        self.assertEqual(len(content),10)
        questions=[c['question'] for c in content]
        self.assertEqual(len(questions),len(set(questions)))
        self.assertIn('What is encoding?',questions)
        self.assertTrue(any('retroactive interference' in q for q in questions))
        self.assertTrue(all('Explain this passage' not in q for q in questions))
    def test_selected_lecture_state_excludes_other_content_and_history(self):
        other=core.import_source(self.db,self.ws,dict(fixture(),title='Other lecture',text='Classical conditioning is learning an association between stimuli.'))['id']
        core.make_draft(self.db,self.ws,other,'guide')
        index=core.lecture_index(self.db,self.ws)
        self.assertEqual(len(index['lectures']),2)
        self.assertNotIn('text',index['lectures'][0])
        snap=core.snapshot(self.db,self.ws,self.sid)
        self.assertEqual([s['id'] for s in snap['sources']],[self.sid])
        self.assertNotIn(other,str(snap['events']))
    def test_edited_published_material_needs_fresh_review(self):
        did=self.draft();self.approve(did)
        row=json.loads(core.draft_row(self.db,self.ws,did)['content']);row[0]['text']='Teacher revised key point.'
        edited=core.edit_draft(self.db,self.ws,did,{'content':row})['id']
        self.assertEqual(core.library(self.db,self.ws)['items'],[])
        self.assertEqual(core.draft_row(self.db,self.ws,edited)['status'],'draft')
        with self.assertRaises(ValueError):self.approve(did)
        self.approve(edited)
        self.assertEqual(core.library(self.db,self.ws)['items'][0]['content'][0]['text'],'Teacher revised key point.')
    def test_edit_rejects_invalid_citations_and_other_workspace(self):
        did=self.draft();rows=json.loads(core.draft_row(self.db,self.ws,did)['content']);rows[0]['citation']='p99'
        with self.assertRaises(ValueError):core.edit_draft(self.db,self.ws,did,{'content':rows})
        other,_=core.new_workspace(self.db)
        with self.assertRaises(LookupError):core.edit_draft(self.db,other,did,{'content':rows})
    def test_new_transcript_uses_local_definition_questions(self):
        sid=core.import_source(self.db,self.ws,dict(fixture(),text='Classical conditioning is learning an association between stimuli.'))['id']
        did=core.make_draft(self.db,self.ws,sid,'questions')['id']
        rows=json.loads(core.draft_row(self.db,self.ws,did)['content'])
        self.assertEqual(rows[0]['question'],'What is classical conditioning?')
        self.assertEqual(rows[0]['method'],'definition-rule')
    def test_changed_evidence_does_not_reuse_prepared_example_answers(self):
        payload=fixture();payload['version']=1;payload['text']=payload['text'].replace('A vivid memory does not guarantee an accurate memory.','A vivid memory needs careful checking.')
        core.revise(self.db,self.ws,self.sid,payload)
        rows=json.loads(core.draft_row(self.db,self.ws,self.draft())['content'])
        self.assertFalse(any(c['method']=='prepared-example' and c['citation']=='p05' for c in rows))
    def test_exact_reported_encoding_correction_changes_answer_and_keeps_question(self):
        did=core.make_draft(self.db,self.ws,self.sid,'questions')['id'];self.approve(did)
        payload=fixture();payload['version']=1
        payload['text']=payload['text'].replace('Encoding gets information into memory,','Encoding gets information into a bowl,')
        core.revise(self.db,self.ws,self.sid,payload)
        self.assertEqual(core.library(self.db,self.ws)['items'],[])
        with self.assertRaises(ValueError):self.approve(did)
        updated=core.make_draft(self.db,self.ws,self.sid,'questions')['id']
        draft=core.draft_row(self.db,self.ws,updated);rows=json.loads(draft['content'])
        encoding=[c for c in rows if c['question']=='What is encoding?']
        self.assertEqual(len(encoding),1)
        self.assertEqual(encoding[0]['text'],'Encoding gets information into a bowl.')
        self.assertEqual(encoding[0]['citation'],'p01')
        self.assertEqual(encoding[0]['method'],'definition-rule')
        self.assertEqual(draft['version'],2);self.assertEqual(draft['status'],'draft')
        self.assertEqual(rows[0]['question'],'What is encoding?')
        self.assertTrue(any(c['question']=='What is storage?' for c in rows))
        self.assertTrue(any(c['question']=='What is retrieval?' for c in rows))
        repeated=core.make_draft(self.db,self.ws,self.sid,'questions')['id']
        self.assertEqual(json.loads(core.draft_row(self.db,self.ws,repeated)['content']),rows)
    def test_wrong_transcription_corrected_to_memory_keeps_encoding_question(self):
        wrong=fixture();wrong['text']=wrong['text'].replace('Encoding gets information into memory,','Encoding gets information into a bowl,')
        wrong_id=core.import_source(self.db,self.ws,wrong)['id']
        first=core.make_draft(self.db,self.ws,wrong_id,'questions')['id']
        before=json.loads(core.draft_row(self.db,self.ws,first)['content'])
        self.assertEqual(next(c for c in before if c['question']=='What is encoding?')['text'],'Encoding gets information into a bowl.')
        # The in-memory negative control is not a public factual endorsement.
        correction={'text':wrong['text'].replace('into a bowl,','into memory,'),'version':1}
        # Another source in this test workspace already owns the corrected text;
        # use an isolated teacher workspace to reflect the normal one-lecture path.
        fresh,_=core.new_workspace(self.db)
        sid=core.import_source(self.db,fresh,wrong)['id']
        draft=core.make_draft(self.db,fresh,sid,'questions')['id']
        core.revise(self.db,fresh,sid,correction)
        revised=core.make_draft(self.db,fresh,sid,'questions')['id']
        row=core.draft_row(self.db,fresh,revised);content=json.loads(row['content'])
        encoding=[c for c in content if c['question']=='What is encoding?']
        self.assertEqual(len(encoding),1)
        self.assertEqual(encoding[0]['text'],'Getting information into memory.')
        self.assertEqual(encoding[0]['citation'],'p01')
        self.assertEqual(row['version'],2);self.assertEqual(row['status'],'draft')
        self.assertNotIn('bowl',str(content))
        self.assertEqual(core.draft_row(self.db,fresh,draft)['status'],'stale')
    def test_coordinated_definition_answers_use_current_clauses(self):
        defs=dict(core.learning.definitions('Encoding gets information into a bowl, storage keeps it available over time, and retrieval brings it back when we need it.'))
        self.assertEqual(defs['Encoding'],'Encoding gets information into a bowl.')
        self.assertEqual(defs['Storage'],'storage keeps it available over time.')
        self.assertEqual(defs['Retrieval'],'retrieval brings it back when we need it.')
    def test_definition_correction_accepts_colon_and_common_definition_forms(self):
        for text in ['Encoding: translating information into symbols.','Encoding means translating information into symbols.','Encoding is defined as translating information into symbols.','Encoding gets information into symbols']:
            defs=core.learning.definitions(text)
            self.assertEqual(defs[0][0],'Encoding')
            self.assertIn('symbols',defs[0][1])
    def test_commas_and_negation_within_a_definition_are_retained(self):
        defs=dict(core.learning.definitions('Encoding means arranging names, dates, and examples, not storing a perfect recording.'))
        self.assertIn('names, dates, and examples, not storing',defs['Encoding'])
    def test_no_generic_question_invented_for_unrecognized_text(self):
        sid=core.import_source(self.db,self.ws,dict(fixture(),text='Today we talked about a number of ideas. Please read the notes carefully.'))['id']
        did=core.make_draft(self.db,self.ws,sid,'questions')['id']
        self.assertEqual(json.loads(core.draft_row(self.db,self.ws,did)['content']),[])
        with self.assertRaises(ValueError):self.approve(did)
    def test_paragraph_qualifiers_preserved(self):
        ps=core.passages(self.db,self.sid,1)
        self.assertEqual(len(ps),6)
        self.assertIn('does not guarantee',ps[4]['text'])
        self.assertEqual(core.retrieve(ps,'photosynthesis'),[])
        self.assertEqual(len(core.retrieve(ps,'photosynthesis',method='full')),6)

if __name__=='__main__':unittest.main(verbosity=2)
