import os
from neo4j import GraphDatabase
import redis

def main():
    uri = os.getenv('NEO4J_URI', 'bolt://localhost:7687')
    auth = tuple(os.getenv('NEO4J_AUTH', 'neo4j/password').split('/', 1))
    print('Neo4j uri', uri)
    driver = GraphDatabase.driver(uri, auth=auth)
    with driver.session() as session:
        result = session.run('RETURN 1 AS ok')
        print('Neo4j result', result.single()['ok'])
    driver.close()

    r = redis.Redis(host='localhost', port=6379, db=0)
    print('Redis ping', r.ping())

if __name__ == '__main__':
    main()
