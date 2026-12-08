import json
from django.contrib.auth import get_user_model
from django.test import TestCase
from .models import Workspace
class WorkspaceTest(TestCase):
    def test_authentication_and_isolation(self):
        u=get_user_model().objects.create_user(username='um',password='test-password-123')
        v=get_user_model().objects.create_user(username='dois',password='test-password-123')
        self.assertEqual(self.client.get('/api/workspace/').status_code,401)
        self.client.force_login(u)
        self.assertEqual(self.client.get('/').status_code,200)
        data={'schema':1,'draft':{},**{k:[] for k in ['clients','contracts','budgets','teams','production','assets','fleet','materials','finance','prices']}}
        self.assertEqual(self.client.put('/api/workspace/',json.dumps(data),content_type='application/json').status_code,200)
        self.assertEqual(self.client.get('/api/workspace/').json(),data)
        self.client.force_login(v)
        self.assertEqual(self.client.get('/api/workspace/').json(),{})
        self.assertEqual(Workspace.objects.count(),1)
