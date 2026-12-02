import tempfile, unittest, json
from pathlib import Path
from sync import build

class TestCatalog(unittest.TestCase):
    def test_build(self):
        rows = [{'content_id':f'tmdb:{i}', 'content_type':'movie','name':f'Title {i}','added_at':i,'addon_base_url':'https://private.example/token','poster':'https://private.example/token'} for i in range(205)]
        rows += [rows[0], {'content_id':'tt12345','content_type':'series','name':'Series'}, {'content_id':'private:token','content_type':'movie','name':'Private'}]
        with tempfile.TemporaryDirectory() as d:
            build(rows,d)
            p=Path(d)
            read=lambda f:json.loads((p/f).read_text())
            self.assertEqual(len(read('manifest.json')['catalogs']),6)
            first=read('catalog/movie/library.json')['metas']
            self.assertEqual(len(first),100)
            self.assertEqual(first[0]['id'],'tmdb:204')
            self.assertEqual(len(read('catalog/movie/library/skip=200.json')['metas']),5)
            self.assertEqual(read('catalog/movie/library/skip=300.json')['metas'],[])
            self.assertNotIn('private.example',str(first))
            self.assertEqual(len(read('catalog/series/library.json')['metas']),1)

    def test_poster_sources(self):
        from sync import meta
        row = {'content_id':'tt12345','content_type':'movie','name':'Example'}
        self.assertEqual(meta(row)['poster'], 'https://images.metahub.space/poster/medium/tt12345/img')
        self.assertEqual(meta(dict(row, poster='https://private.example/secret'))['poster'], meta(row)['poster'])
        self.assertEqual(meta(dict(row, poster='https://m.media-amazon.com/images/M/example.jpg'))['poster'], 'https://m.media-amazon.com/images/M/example.jpg')
        self.assertNotIn('poster', meta(dict(row, content_id='tmdb:123', poster='https://image.tmdb.org/t/p/w500/a.jpg?key=secret')))
