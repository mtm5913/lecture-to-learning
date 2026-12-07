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
    text='## F01'+text.split('## F01',1)[1]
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
    def test_exact_citations_and_context(self):
        d=self.draft();snap=core.snapshot(self.db,self.ws)
        draft=snap['drafts'][0];ps={p['pid']:p for p in snap['sources'][0]['passages']}
        self.assertEqual(len(draft['content']),6)
        for c in draft['content']: self.assertEqual(c['text'],ps[c['citation']]['text'])
        self.assertIn('does not guarantee',draft['content'][4]['text'])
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
        p=fixture();p['text']=p['text'].replace('Names, numbers','Names, examples, numbers')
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
    def test_paragraph_qualifiers_preserved(self):
        ps=core.passages(self.db,self.sid,1)
        self.assertEqual(len(ps),6)
        self.assertIn('does not guarantee',ps[4]['text'])
        self.assertEqual(core.retrieve(ps,'photosynthesis'),[])
        self.assertEqual(len(core.retrieve(ps,'photosynthesis',method='full')),6)

if __name__=='__main__':unittest.main(verbosity=2)
