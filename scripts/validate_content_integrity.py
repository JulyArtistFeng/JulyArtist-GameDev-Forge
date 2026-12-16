"""Validate normalized content-integrity-input/1 inventories deterministically."""
import argparse, hashlib, json, re
from pathlib import Path

def insist(ok,msg):
    if not ok: raise ValueError(msg)
def text(value,label):
    insist(type(value) is str and value.strip(),label+" must be non-empty text")
def exact_obj(value,fields,label):
    insist(type(value) is dict,label+" must be an object")
    insist(set(value)==set(fields),label+" fields mismatch")
def safe_path(value):
    text(value,"source.path")
    p=Path(value)
    insist(not p.is_absolute() and "\\" not in value and all(part not in ("",".","..") for part in value.split("/")),"source.path must be a normalized relative POSIX path")

def verify_source_files(source_map, source_root):
    root = Path(source_root).resolve(strict=True)
    insist(root.is_dir(), "source root must be a directory")
    verified = 0
    total_bytes = 0
    for relative, expected_hash in source_map.items():
        candidate = root.joinpath(*relative.split("/"))
        resolved = candidate.resolve(strict=True)
        try:
            resolved.relative_to(root)
        except ValueError as error:
            raise ValueError("source path escapes source root: " + relative) from error
        insist(resolved.is_file(), "source path is not a regular file: " + relative)
        digest = hashlib.sha256()
        with resolved.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
                total_bytes += len(chunk)
        insist(digest.hexdigest() == expected_hash, "source SHA-256 mismatch: " + relative)
        verified += 1
    return {"status": "VERIFIED", "files_verified": verified, "bytes_hashed": total_bytes}


def validate(data, source_root=None):
    exact_obj(data,("format","project","sources","entities","references","acyclic_relations","base_locale","locales","asset_ids","asset_refs"),"inventory")
    insist(data["format"]=="content-integrity-input/1","unknown content inventory format")
    project=data["project"]; exact_obj(project,("commit","design_revision"),"project")
    insist(type(project["commit"]) is str and re.fullmatch(r"[0-9a-fA-F]{40}",project["commit"]),"project.commit must be full SHA")
    text(project["design_revision"],"project.design_revision")
    sources=data["sources"]; insist(type(sources) is list and sources,"sources must be a non-empty list")
    source_map={}
    for source in sources:
        exact_obj(source,("path","sha256"),"source"); safe_path(source["path"])
        insist(type(source["sha256"]) is str and re.fullmatch(r"[0-9a-f]{64}",source["sha256"]),"invalid source SHA-256")
        insist(source["path"] not in source_map,"duplicate source path"); source_map[source["path"]]=source["sha256"]
    source_verification = verify_source_files(source_map, source_root) if source_root is not None else {"status": "NOT_REQUESTED", "files_verified": 0, "bytes_hashed": 0}
    entities=data["entities"]; insist(type(entities) is list,"entities must be a list")
    entity_keys=set()
    for entity in entities:
        exact_obj(entity,("kind","id","source"),"entity")
        for key in ("kind","id","source"): text(entity[key],"entity."+key)
        identity=(entity["kind"],entity["id"])
        insist(identity not in entity_keys,"duplicate entity ID: "+str(identity)); entity_keys.add(identity)
        insist(entity["source"] in source_map,"entity source missing from source manifest: "+entity["source"])
    refs=data["references"]; insist(type(refs) is list,"references must be a list")
    findings=[]; edges={}
    acyclic=data["acyclic_relations"]
    insist(type(acyclic) is list and all(type(x) is str and x.strip() for x in acyclic),"acyclic_relations must be a text list")
    insist(len(acyclic)==len(set(acyclic)),"duplicate acyclic relation")
    for ref in refs:
        exact_obj(ref,("from_kind","from_id","relation","to_kind","to_id","required"),"reference")
        for key in ("from_kind","from_id","relation","to_kind","to_id"): text(ref[key],"reference."+key)
        insist(type(ref["required"]) is bool,"reference.required must be boolean")
        origin=(ref["from_kind"],ref["from_id"]); target=(ref["to_kind"],ref["to_id"])
        if origin not in entity_keys:
            findings.append({"severity":"error","code":"missing_reference_origin","subject":str(origin),"message":"reference origin entity does not exist"}); continue
        if target not in entity_keys:
            findings.append({"severity":"error" if ref["required"] else "warning","code":"unresolved_reference","subject":str(origin),"message":"target "+str(target)+" missing for relation "+ref["relation"]}); continue
        if ref["relation"] in acyclic:
            edges.setdefault(ref["relation"],{}).setdefault(origin,set()).add(target); edges[ref["relation"]].setdefault(target,set())
    for relation,graph in edges.items():
        indegree={node:0 for node in graph}
        for targets in graph.values():
            for target in targets: indegree[target]+=1
        queue=[node for node,degree in indegree.items() if degree==0]; visited=0
        while queue:
            node=queue.pop(); visited+=1
            for target in graph[node]:
                indegree[target]-=1
                if indegree[target]==0: queue.append(target)
        if visited<len(graph):
            cyclic=sorted(str(node) for node,degree in indegree.items() if degree>0)
            findings.append({"severity":"error","code":"dependency_cycle","subject":relation,"message":"cycle detected among "+", ".join(cyclic)})
    text(data["base_locale"],"base_locale")
    locales=data["locales"]; insist(type(locales) is list,"locales must be a list")
    locale_map={}
    for locale in locales:
        exact_obj(locale,("locale","keys"),"locale"); text(locale["locale"],"locale.locale")
        insist(locale["locale"] not in locale_map,"duplicate locale")
        keys=locale["keys"]; insist(type(keys) is list and all(type(k) is str and k.strip() for k in keys),"locale.keys must be a text list")
        insist(len(keys)==len(set(keys)),"duplicate localization key in "+locale["locale"]); locale_map[locale["locale"]]=set(keys)
    if locales:
        insist(data["base_locale"] in locale_map,"base locale is missing from locale sets")
        base=locale_map[data["base_locale"]]
        for locale,keys in locale_map.items():
            if locale!=data["base_locale"]:
                missing=sorted(base-keys); extra=sorted(keys-base)
                if missing or extra: findings.append({"severity":"error","code":"locale_key_parity","subject":locale,"message":"missing keys="+str(missing)+"; extra keys="+str(extra)})
    asset_ids=data["asset_ids"]; insist(type(asset_ids) is list and all(type(x) is str and x.strip() for x in asset_ids),"asset_ids must be a text list")
    insist(len(asset_ids)==len(set(asset_ids)),"duplicate asset ID")
    asset_refs=data["asset_refs"]; insist(type(asset_refs) is list,"asset_refs must be a list")
    for ref in asset_refs:
        exact_obj(ref,("owner_kind","owner_id","asset_id"),"asset_ref")
        for key in ("owner_kind","owner_id","asset_id"): text(ref[key],"asset_ref."+key)
        owner=(ref["owner_kind"],ref["owner_id"])
        if owner not in entity_keys: findings.append({"severity":"error","code":"missing_asset_owner","subject":str(owner),"message":"asset owner entity does not exist"})
        if ref["asset_id"] not in asset_ids: findings.append({"severity":"error","code":"missing_asset","subject":str(owner),"message":"asset ID "+ref["asset_id"]+" is not in the asset registry"})
    errors=sum(f["severity"]=="error" for f in findings); warnings=sum(f["severity"]=="warning" for f in findings)
    return {"result":"FAIL" if errors else "PASS","format":"content-integrity-report/1","project":project,"counts":{"sources":len(sources),"entities":len(entities),"references":len(refs),"locales":len(locales),"assets":len(asset_ids),"asset_refs":len(asset_refs)},"errors":errors,"warnings":warnings,"findings":findings,"source_verification":source_verification,"scope":"normalized inventory consistency; source bytes are checked only when --source-root is supplied; does not prove runtime reachability, narrative quality or balance"}

def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument("file",type=Path); parser.add_argument("--source-root",type=Path,help="project root used to verify listed source file SHA-256 values"); args=parser.parse_args()
    try:
        result=validate(json.loads(args.file.read_text(encoding="utf-8-sig")),source_root=args.source_root); print(json.dumps(result,ensure_ascii=False,indent=2)); return 0 if result["result"]=="PASS" else 1
    except (OSError,ValueError,TypeError,KeyError) as error: parser.exit(2,"CHECK: "+str(error)+"\n")
if __name__=="__main__": raise SystemExit(main())
