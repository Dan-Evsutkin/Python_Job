import requests


class YouGileAPI:

    def __init__(self, url):
        self.url = url

    def auth(self, email, password, name):
        User = {
        'login': email,
        'password': password,
        'name': name
        }
        compani_resp = requests.post(self.url + '/auth/companies', json=User)
        compani_id = compani_resp.json()['content'][0]['id']
        body_key = {
            "login": "danevsutkin320@gmail.com",
            "password": "3e.kwkKfHRVXAeb",
            "companyId": compani_id
        }
        resp_key = requests.post(self.url + '/auth/keys', json=body_key)
        post_key = resp_key.json()['key']
        self.pkey = post_key
        self.company_id = compani_id
        key = 'ktxa+nrpeFqb3+K3rXIql8be5tzdIBDr6xhG0WpCa+f+twCkK0bWE+Eas5VpbPAc'
        #self.key = key
        token = {
            'Authorization': 'Bearer ' + self.pkey,
            'Content-Type': 'application/json'
        }
        project_resp = requests.get(self.url + '/projects', headers=token)
        project_id = project_resp.json()['content'][0]['id']
        self.project_id = project_id
        self.token = token

    def get_project(self):
        get_project = requests.get(self.url + '/projects/' +
            self.project_id, headers=self.token)
        assert get_project.status_code == 200

    def put_project(self, tittle):
        body_project = {
            "deleted": False,
            "title": tittle,
            "users": {
                '04c60062-458f-4b00-bc76-a7fde791180e': 'admin'
            }
        }
        put_project = requests.put(self.url + '/projects/'
            + self.project_id, headers=self.token, json=body_project)
        assert put_project.status_code == 200

    def creat_project(self, title_pj):
        creat_body = {
            "title": title_pj,
            "users":
            {
                "04c60062-458f-4b00-bc76-a7fde791180e": "admin"
                }
                }
        creat_project = requests.post(self.url + '/projects/',
            json=creat_body, headers=self.token)
        assert creat_project.status_code == 201

    def delite_key(self):
        dkey_body = {
            'key': self.pkey
        }
        dkey = requests.delete(self.url + '/auth/keys/'
            + self.pkey, json=dkey_body)
        assert dkey.status_code == 200

    def negative_get_project(self):
        get_project = requests.get(self.url + '/projects/' +
                                   self.project_id)
        assert get_project.status_code == 401

    def negative_creat_project(self):
        creat_body = {
            "title": '',
            "users":
            {
                "04c60062-458f-4b00-bc76-a7fde791180e": "admin"
                }
                }
        creat_project = requests.post(self.url + '/projects/', json=creat_body,
            headers=self.token)
        assert creat_project.status_code == 400

    def negative_put_project(self, title):
        body_project = {
            "deleted": False,
            "title": title,
            "users":
            {
                "04c60062-458f-4b00-bc76-a7fde791180e": ""
                }
        }
        put_project = requests.put(self.url + '/projects/'
            + self.project_id, headers=self.token, json=body_project)
        assert put_project.status_code == 400
