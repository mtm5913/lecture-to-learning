import json,os,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app'))
import core,rag,semantic
class RagChecks(unittest.TestCase):
 def setUp(self):
  self.db=core.connect(':memory:');core.init(self.db);self.ws,_=core.new_workspace(self.db)
  self.s=core.import_source(self.db,self.ws,{'permitted':True,'title':'Test','origin':'Original synthetic','permission':'Authored test','text':'Encoding gets information into memory. Storage keeps information available over time.'})
 def tearDown(self):self.db.close()
 def test_migration_and_old_local_workflow(self):
  d=core.make_draft(self.db,self.ws,self.s['id'],'questions');self.assertEqual(core.snapshot(self.db,self.ws)['drafts'][0]['metadata'],{})
 def test_consent_before_provider(self):
  with patch.object(rag,'generate') as generate:
   with self.assertRaises(ValueError):rag.prepare(self.db,self.ws,{'source':self.s['id'],'format':'questions','goal':'encoding'})
   generate.assert_not_called()
 def test_foreign_source_cannot_generate(self):
  other,_=core.new_workspace(self.db)
  with patch.object(rag,'generate') as generate:
   with self.assertRaises(LookupError):rag.prepare(self.db,other,{'source':self.s['id'],'allow_external':True})
   generate.assert_not_called()
 def test_quote_and_citation_contract(self):
  p=core.passages(self.db,self.s['id'],1)
  row={'heading':'Encoding','question':'What is encoding?','answer':'Taking information into memory.','citation':'p01','support_quote':'Encoding gets information into memory.'}
  self.assertEqual(len(rag.validate({'supported':True,'items':[row]},p,'questions')),1)
  for change in [{'citation':'p99'},{'support_quote':'An invented quotation.'}]:
   with self.assertRaises(RuntimeError):rag.validate({'supported':True,'items':[dict(row,**change)]},p,'questions')
 def test_quote_ids_resolve_original_sentence_and_reject_other_passage(self):
  p=core.passages(self.db,self.s['id'],1)
  row={'heading':'Encoding','question':'What is encoding?','answer':'Taking information into memory.','citation':'p01','support_quote_ids':['p01-q01']}
  c=rag.validate({'supported':True,'items':[row]},p,'questions')[0]
  self.assertEqual(c['support_quotes'],['Encoding gets information into memory.'])
  with self.assertRaises(RuntimeError):rag.validate({'supported':True,'items':[dict(row,support_quote_ids=['p99-q01'])]},p,'questions')
 def test_unsupported_never_creates_items(self):
  self.assertEqual(rag.validate({'supported':False,'items':[]},[],'questions'),[])
 def test_changed_source_during_generation_rejects_draft(self):
  p=core.passages(self.db,self.s['id'],1)
  def generate(*a):
   core.revise(self.db,self.ws,self.s['id'],{'version':1,'text':p[0]['text']+' This is a correction.'})
   return {'supported':True,'items':[{'heading':'Encoding','question':'What is encoding?','answer':'Memory input.','citation':'p01','support_quote':'Encoding gets information into memory.'}]},'mock-unit-only'
  with patch.object(semantic,'enabled',return_value=True),patch.object(semantic,'prepare',return_value=[]),patch.object(semantic,'select_evidence',return_value={'passages':[dict(p[0],chunk_id='p01-c01',score=0.8)]}),patch.object(rag,'generate',side_effect=generate):
   with self.assertRaises(ValueError):rag.prepare(self.db,self.ws,{'source':self.s['id'],'format':'questions','goal':'encoding','allow_external':True})
  self.assertEqual(core.snapshot(self.db,self.ws)['drafts'],[])
 def test_blank_topic_uses_lecture_overview(self):
  p=core.passages(self.db,self.s['id'],1)
  generated={'supported':True,'items':[{'heading':'Encoding','question':'What is encoding?','answer':'Information entering memory.','citation':'p01','support_quote_ids':['p01-q01']}]}
  with patch.object(semantic,'enabled',return_value=True),patch.object(semantic,'select_evidence',return_value={'passages':[dict(p[0],chunk_id='p01-c01',score=.9)],'selection_mode':'lecture-overview'}) as retrieve,patch.object(rag,'generate',return_value=(generated,'unit-mock')) as generate:
   r=rag.prepare(self.db,self.ws,{'source':self.s['id'],'format':'guide','goal':'   ','allow_external':True})
   self.assertIn('id',r);self.assertEqual(retrieve.call_args.args[-1],'');self.assertIn('main concepts',generate.call_args.args[0])
   self.assertEqual(r['trace']['query'],'')
 def test_long_chunks_cover_end_and_keep_parent(self):
  text='word '*700;c=semantic.chunks([{'pid':'p01','text':text}]);self.assertGreater(len(c),1);self.assertEqual(c[-1]['end'],len(text));self.assertTrue(all(p['pid']=='p01' and len(p['text'])<=1200 for p in c))
if __name__=='__main__':unittest.main()
