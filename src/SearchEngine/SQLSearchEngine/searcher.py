'''
Created on Sep 7, 2013

@author: karurosu
'''

import sqlite3

class searcher(object):
    def __init__(self, dbname):
        self.con = sqlite3.connect(dbname)

    def __del__(self):
        self.con.close()

    def dbcommit(self):
        self.con.commit()

    def search(self, query):
        tokens = ["'{0}'".format(token.strip().lower()) for token in query.split(" ") if token.strip() != ""]

        #qrystr = "select distinct url from wordlocation w join wordlist wl  on wl.rowid = w.wordid join urllist u on u.rowid = w.urlid where wl.word in ("+",".join(tokens)+")"
        qrystr = """select count (word) as Frecuency, url, word from wordlocation w
join wordlist wl  on wl.rowid = w.wordid
join urllist u on u.rowid = w.urlid
where wl.word in ("""+",".join(tokens)+""")
group by url
order by frecuency desc"""
        print qrystr
        c = self.con.execute(qrystr)
        return [(x[1],x[0])for x in c.fetchall()]
    
    def printResults(self, query):
        orig = self.search(query)
        scores = self.normalizescores(orig)
        for r in scores:
            print "{0} ({2}) - {1}".format(r[1],r[0], r[2])
            
    def normalizescores(self,scores,smallIsBetter=0):
        vsmall=0.00001 # Avoid division by zero errors
        if smallIsBetter:
            minscore=min([x[1] for x in scores])
            return [ [ x[0], float(minscore)/max(vsmall,x[1]), x[1] ] for x in scores]
        else:
            maxscore=max([x[1] for x in scores])
            if maxscore==0: maxscore=vsmall
            return [ [ x[0], float(x[1])/maxscore, x[1] ] for x in scores]
      
if __name__ == "__main__":
    s = searcher('searchindex.db')
    
    s.printResults('python')