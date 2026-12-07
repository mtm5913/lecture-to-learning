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
