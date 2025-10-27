import couchdb
import redis
import json

couch = couchdb.Server('http://admin:12345@localhost:5984/')
db = couch['telcom']

redis_server = redis.Redis(host='localhost', port=6379)

def get_customer(doc_id):
    cached_doc = redis_server.get(doc_id)
    if cached_doc:
        return json.loads(cached_doc)

    try:
        customer = db.get(doc_id)
    except couchdb.http.ResourceNotFound:
        return None

    redis_server.setex(doc_id, 600, json.dumps(customer))
    return customer

for doc_id in db:
    doc = get_customer(doc_id)
    print('Customer:', doc)
