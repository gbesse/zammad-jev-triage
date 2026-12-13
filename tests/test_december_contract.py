import unittest
from app import process
class Contract(unittest.TestCase):
    def test_empty_customer_article_uses_no_decision_or_effect(self):
        def forbidden(*args): self.fail("unexpected provider or writer")
        event={'ticket':{'id':21,'title':' '},'article':{'sender':'Customer','body':'<p>&nbsp;</p>'}}
        self.assertEqual(process(event,evaluate=forbidden,update=forbidden),{'skipped':'empty_public_article'})
