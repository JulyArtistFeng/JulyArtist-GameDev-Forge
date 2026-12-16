"""Validate engine-neutral game art/audio manifests and optional file hashes."""
import argparse, hashlib, json, re
from pathlib import Path, PurePosixPath

HASH = re.compile(r"^[a-f0-9]{64}$")
STATES = {"draft", "candidate", "approved", "deprecated"}
RIGHTS = {"original_work", "licensed", "public_domain", "review_required", "restricted"}
REVIEWS = {"not_assessed", "pass", "fail"}

def need(ok, message):
    if not ok: raise ValueError(message)

def common(a, label):
    need(isinstance(a, dict), f"{label}: asset must be an object")
    for key in ("id","path","sha256","source","license","placeholder","production_state","ai_disclosure"):
        need(key in a, f"{label}: missing {key}")
    need(isinstance(a["id"],str) and re.fullmatch(r"[a-z][a-z0-9-]{0,63}",a["id"]),f"{label}: invalid id")
    path=a["path"]
    need(isinstance(path,str) and path.strip() and "\\" not in path,f"{label}: invalid path")
    p=PurePosixPath(path)
    need(not p.is_absolute() and ".." not in p.parts and "." not in p.parts,f"{label}: unsafe path")
    need(a["sha256"] is None or (isinstance(a["sha256"],str) and HASH.fullmatch(a["sha256"])),f"{label}: invalid sha256")
    need(type(a["placeholder"]) is bool,f"{label}: placeholder must be boolean")
    need(a["production_state"] in STATES,f"{label}: invalid production_state")
    need(a["ai_disclosure"] in {"not_applicable","review_required","disclosed"},f"{label}: invalid ai_disclosure")
    s=a["source"]
    need(isinstance(s,dict) and s.get("kind") in {"generated","authored","licensed","procedural"} and type(s.get("ai_generated")) is bool,f"{label}: invalid source")
    if s["kind"]=="generated": need(bool(s.get("tool")) and s["ai_generated"],f"{label}: generated source requires tool and AI flag")
    l=a["license"]
    need(isinstance(l,dict) and l.get("status") in RIGHTS and isinstance(l.get("basis"),str) and l["basis"].strip(),f"{label}: invalid license")
    if l["status"]=="licensed": need(bool(l.get("source_url") or l.get("attribution")),f"{label}: licensed asset needs source URL or attribution")

def approved(a,label,review_fields):
    if a["production_state"]!="approved": return
    need(not a["placeholder"],f"{label}: placeholder cannot be approved")
    need(isinstance(a["sha256"],str) and HASH.fullmatch(a["sha256"]),f"{label}: approved asset needs sha256")
    need(a["license"]["status"] in {"original_work","licensed","public_domain"},f"{label}: rights unresolved")
    need(a["ai_disclosure"] in {"not_applicable","disclosed"},f"{label}: AI disclosure incomplete")
    for field in review_fields: need(a[field]=="pass",f"{label}: {field} must pass")

def validate(data, manifest=None, check_files=False):
    need(isinstance(data,dict),"manifest must be an object")
    fmt=data.get("format")
    need(fmt in {"game-art-manifest/1","game-audio-manifest/1"},"unsupported manifest format")
    need(bool(data.get("project_id")) and bool(data.get("design_revision")),"project_id and design_revision required")
    assets=data.get("assets")
    need(isinstance(assets,list) and assets,"assets must be a non-empty array")
    ids=set(); paths=set()
    for i,a in enumerate(assets):
        label=f"assets[{i}]"; common(a,label)
        need(a["id"] not in ids,f"{label}: duplicate id")
        need(a["path"] not in paths,f"{label}: duplicate path")
        ids.add(a["id"]); paths.add(a["path"])
        if fmt=="game-art-manifest/1":
            need(a.get("category") in {"character","creature","environment","tile","portrait","ui","icon","effect","texture","font","other"},f"{label}: invalid category")
            d=a.get("dimensions_px"); pivot=a.get("pivot")
            need(isinstance(d,list) and len(d)==2 and all(type(x) is int and x>0 for x in d),f"{label}: invalid dimensions")
            need(type(a.get("frames")) is int and a["frames"]>0,f"{label}: invalid frames")
            need(isinstance(pivot,list) and len(pivot)==2 and all(isinstance(x,(int,float)) and 0<=x<=1 for x in pivot),f"{label}: invalid pivot")
            need(a.get("visual_review") in REVIEWS,f"{label}: invalid visual_review")
            approved(a,label,("visual_review",))
        else:
            need(a.get("category") in {"music","sfx","ambience","voice","ui"},f"{label}: invalid category")
            need(type(a.get("duration_ms")) is int and a["duration_ms"]>0,f"{label}: invalid duration")
            need(type(a.get("sample_rate_hz")) is int and a["sample_rate_hz"]>=8000,f"{label}: invalid sample rate")
            need(type(a.get("channels")) is int and 1<=a["channels"]<=8,f"{label}: invalid channels")
            need(type(a.get("loop")) is bool and bool(a.get("bus")),f"{label}: loop and bus required")
            need(a.get("playback_review") in REVIEWS and a.get("mix_review") in REVIEWS,f"{label}: invalid audio review")
            approved(a,label,("playback_review","mix_review"))
        if check_files:
            need(manifest is not None and isinstance(a["sha256"],str) and HASH.fullmatch(a["sha256"]),f"{label}: --check-files needs manifest path and sha256")
            target=manifest.parent.joinpath(*PurePosixPath(a["path"]).parts)
            need(target.is_file(),f"{label}: missing file {a['path']}")
            need(hashlib.sha256(target.read_bytes()).hexdigest()==a["sha256"],f"{label}: hash mismatch")
    return {"result":"PASS","format":fmt,"assets":len(assets),"file_hashes_checked":check_files}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("manifest",type=Path); p.add_argument("--check-files",action="store_true"); args=p.parse_args()
    try:
        data=json.loads(args.manifest.read_text(encoding="utf-8"))
        print(json.dumps(validate(data,args.manifest.resolve(),args.check_files),ensure_ascii=False)); return 0
    except (OSError,ValueError,TypeError) as e:
        print(json.dumps({"result":"INVALID","reason":str(e)},ensure_ascii=False)); return 2
if __name__=="__main__": raise SystemExit(main())
