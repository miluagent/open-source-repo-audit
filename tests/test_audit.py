import sys, unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
import audit as A

def repo(**kw):
    d = dict(full_name="x/y", description="d", stargazers_count=10, forks_count=1,
             open_issues_count=0, language="Python", homepage=None, archived=False,
             fork=False, license={"spdx_id": "MIT"},
             pushed_at=datetime.now(timezone.utc).isoformat(),
             created_at="2020-01-01T00:00:00Z")
    d.update(kw); return d

def ago(days): return (datetime.now(timezone.utc)-timedelta(days=days)).isoformat()

class T(unittest.TestCase):
    def run_audit(self, d):
        with patch.object(A, "fetch", return_value=d): return A.audit("x/y")
    def test_alive_permissive(self): self.assertIn("ADOPT (100/100)", self.run_audit(repo()))
    def test_archived(self): self.assertIn("AVOID (50/100)", self.run_audit(repo(archived=True)))
    def test_no_license_stale(self):
        self.assertIn("AVOID (35/100)", self.run_audit(repo(license=None, pushed_at=ago(400))))
    def test_copyleft_slowing(self):
        self.assertIn("TRIAL (75/100)", self.run_audit(repo(license={"spdx_id":"GPL-3.0"}, pushed_at=ago(200))))
    def test_fork_nonstandard(self):
        self.assertIn("ADOPT (85/100)", self.run_audit(repo(fork=True, license={"spdx_id":"Elastic-2.0"})))
    def test_noassertion(self): self.assertIn("No clear license", self.run_audit(repo(license={"spdx_id":"NOASSERTION"})))
    def test_missing_pushed(self): self.assertIn("No push timestamp", self.run_audit(repo(pushed_at=None)))
    def test_issue_backlog(self):
        self.assertIn("maintainer may be overwhelmed", self.run_audit(repo(open_issues_count=600, pushed_at=ago(100))))

if __name__ == "__main__": unittest.main()
