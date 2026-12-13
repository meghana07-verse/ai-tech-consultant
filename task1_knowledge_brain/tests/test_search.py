import json
from task1_knowledge_brain.retrieval.search import terms

def test_terms_removes_common_words(): assert "how" not in terms("How do I connect my domain")
def test_terms_keeps_domain(): assert "domain" in terms("connect my domain")
def test_terms_lowercases(): assert "refund" in terms("REFUND policy")
def test_terms_ignores_short_words(): assert "to" not in terms("to do it")
def test_terms_returns_set(): assert isinstance(terms("hello world"),set)

import task1_knowledge_brain.ingestion.crawler as crawler
from task1_knowledge_brain.retrieval import search

def test_empty_terms(): assert terms("")==set()
def test_stop_words(): assert terms("what is the")==set()
def test_multiple_terms(): assert terms("connect domain name") >= {"connect","domain","name"}
def test_query_punctuation(): assert terms("domain, setup!")=={"domain","setup"}
def test_query_numbers(): assert "123" in terms("ticket 123")
def test_search_empty_when_no_data(monkeypatch,tmp_path):
    monkeypatch.setattr(search,"DATA",tmp_path); assert search.search_articles("unknown") == []
def test_article_extract_title():
    a=crawler.extract_article("<html><title>Page</title><article id='article-body'><h1>Guide</h1><p>Text here</p></article></html>","https://example.com/a"); assert a["title"]=="Guide"
def test_article_extract_text():
    a=crawler.extract_article("<article id='article-body'><h1>Guide</h1><p>Important content</p></article>","https://example.com/a"); assert "Important content" in a["content"]
def test_article_extract_image():
    a=crawler.extract_article("<article id='article-body'><img src='/x.png' alt='screen'></article>","https://example.com/a"); assert a["images"][0]["url"]=="https://example.com/x.png"
def test_article_image_alt():
    a=crawler.extract_article("<article id='article-body'><img src='/x.png' alt='screen'></article>","https://example.com/a"); assert a["images"][0]["alt"]=="screen"
def test_article_has_url():
    a=crawler.extract_article("<article id='article-body'>hello content</article>","https://example.com/a"); assert a["url"]=="https://example.com/a"
def test_article_has_content_key():
    a=crawler.extract_article("<article id='article-body'>hello content</article>","https://example.com/a"); assert "content" in a
def test_article_has_images_key():
    a=crawler.extract_article("<article id='article-body'>hello content</article>","https://example.com/a"); assert "images" in a
def test_article_no_body_fallback():
    a=crawler.extract_article("<html><body><p>Some content</p></body></html>","https://example.com/a"); assert "Some content" in a["content"]
def test_search_limit(monkeypatch,tmp_path):
    monkeypatch.setattr(search,"DATA",tmp_path)
    for i in range(3): (tmp_path/f"{i}.json").write_text(json.dumps({"title":"domain guide","content":"connect domain","url":str(i)}))
    assert len(search.search_articles("domain",limit=2))==2
def test_search_finds_title(monkeypatch,tmp_path):
    monkeypatch.setattr(search,"DATA",tmp_path); (tmp_path/"a.json").write_text(json.dumps({"title":"Domain Setup","content":"steps","url":"u"}))
    assert search.search_articles("domain")
def test_search_ignores_bad_json(monkeypatch,tmp_path):
    monkeypatch.setattr(search,"DATA",tmp_path); (tmp_path/"bad.json").write_text("{")
    assert search.search_articles("anything")==[]
def test_search_returns_url(monkeypatch,tmp_path):
    monkeypatch.setattr(search,"DATA",tmp_path); (tmp_path/"a.json").write_text(json.dumps({"title":"Domain Setup","content":"domain","url":"u"}))
    assert search.search_articles("domain")[0]["url"]=="u"
def test_terms_deduplicates(): assert len(terms("domain domain domain"))==1
def test_terms_alphanumeric(): assert "abc123" in terms("abc123")
