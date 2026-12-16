import tempfile, unittest
from pathlib import Path
from PIL import Image
from evaluate import validate,score

class Tests(unittest.TestCase):
    def test_metrics(self):
        self.assertEqual(score({"a":"ಕ 12"},{"a":"ಕ 13"})["cer_pct"],25)
        self.assertEqual(score({"a":"ಕ 12"},{"a":"ಕ 13"})["numeric_exact_pct"],0)
        self.assertEqual(score({"a":"ಕ 12"},{"a":"ಕ\n12"})["exact_pct"],100)
        with self.assertRaises(ValueError):
            score({"a":"ಕ"},{})
    def test_splits(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            Image.new("RGB",(4,4)).save(root/"a.png")
            r=dict(id="1",document_id="d1",source_text_id="t1",style_id="w1",source="synthetic",kind="date",image="a.png",bbox_xywh=[0,0,4,4],split="test",status="verified",reviewer="r1",text="12")
            validate([r],root)
            for rs in [[dict(r,status="draft")],[dict(r,bbox_xywh=[2,2,4,4])],[r,dict(r,id="2",split="train")]]:
                with self.assertRaises(ValueError):
                    validate(rs,root)
