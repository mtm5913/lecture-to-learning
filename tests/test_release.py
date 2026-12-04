import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app'))
import version

class RuntimeVersion(unittest.TestCase):
    def test_current_runtime_matches_tracked_manifest(self):
        self.assertTrue(version.release_status()['integrity_ok'])
    def test_modified_runtime_is_detected(self):
        root=Path(__file__).resolve().parents[1]
        manifest=json.loads((root/'app/release.json').read_text())
        with tempfile.TemporaryDirectory() as temp:
            target=Path(temp).resolve()
            for name in list(manifest['files'])+['app/release.json']:
                dst=target/name;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(root/name,dst)
            with patch.object(version,'ROOT',target):
                self.assertTrue(version.release_status()['integrity_ok'])
                with (target/'app/core.py').open('a') as f:f.write('\n# tampered test copy\n')
                self.assertFalse(version.release_status()['integrity_ok'])
    def test_missing_manifest_not_claimed_as_checked(self):
        with tempfile.TemporaryDirectory() as temp,patch.object(version,'ROOT',Path(temp)):
            self.assertFalse(version.release_status()['integrity_ok'])

if __name__=='__main__':unittest.main()
