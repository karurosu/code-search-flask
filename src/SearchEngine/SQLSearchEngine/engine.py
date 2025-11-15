'''
Created on Sep 7, 2013

@author: karurosu
'''

import searcher

def doSearch(term):
    searchEngine = searcher.searcher('searchindex.db')
    results = searchEngine.search(term)
    scores = searchEngine.normalizescores(results)
    
    return [ {'text':"({0[2]} Hits. Score: {0[1]})".format(x), 'link': x[0]} for x in scores ]
    