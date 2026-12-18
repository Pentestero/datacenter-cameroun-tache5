import json
from rdflib import Graph

g = Graph()
g.parse("DataCenter_Cameroun.owl", format="xml")
g.parse("DataCenter_Cameroun_infere.owl", format="xml")

URI = "http://www." + "semanticweb.org/datacenter-cameroun#"
PREFIX = f"PREFIX dc: <{URI}>\n"

def executer_requete(q):
    res = g.query(PREFIX + q)
    return json.dumps([{str(k): str(v).split("#")[-1] for k, v in r.asdict().items()} for r in res], indent=2, ensure_ascii=False)

def api_serveurs_disponibles():
    return executer_requete("""
    SELECT ?serveur ?modele ?vcpuLibre ?ramLibre WHERE {
      ?serveur a dc:ServeurActif ; dc:modele ?modele ; dc:vcpuLibre ?vcpuLibre ; dc:ramLibre ?ramLibre ;
               dc:temperatureActuelle ?temp ; dc:seuilCritique ?seuilTemp ; dc:nbRequetes ?req ; dc:seuilRequetes ?seuilReq .
      OPTIONAL { ?serveur dc:subitPanne ?panne }
      FILTER (?temp <= ?seuilTemp && ?req <= ?seuilReq && !BOUND(?panne))
    }""")

def api_candidats_migration_vm01():
    return executer_requete("""
    SELECT ?serveurCible ?vcpuLibre ?ramLibre WHERE {
      dc:VM_01 dc:vcpu ?vcpuReq ; dc:ram ?ramReq .
      ?serveurCible dc:modele ?modele ; dc:vcpuLibre ?vcpuLibre ; dc:ramLibre ?ramLibre ;
                    dc:temperatureActuelle ?temp ; dc:seuilCritique ?seuilTemp ; dc:nbRequetes ?req ; dc:seuilRequetes ?seuilReq .
      OPTIONAL { ?serveurCible dc:subitPanne ?panne }
      OPTIONAL { ?serveurCible dc:hebergeVM dc:VM_01 . dc:VM_01 dc:statut ?dejaPresent }
      OPTIONAL { ?serveurCible dc:hebergeVM dc:VM_02 . dc:VM_02 dc:statut ?conflitAntiAff }
      FILTER (?vcpuLibre >= ?vcpuReq && ?ramLibre >= ?ramReq && ?temp <= ?seuilTemp && ?req <= ?seuilReq && !BOUND(?panne) && !BOUND(?dejaPresent) && !BOUND(?conflitAntiAff))
    } ORDER BY DESC(?vcpuLibre)""")

if __name__ == "__main__":
    print("=== API 1 : Serveurs disponibles ===")
    print(api_serveurs_disponibles())
    print("\n=== API 2 : Serveurs cibles pour migration VM_01 ===")
    print(api_candidats_migration_vm01())
