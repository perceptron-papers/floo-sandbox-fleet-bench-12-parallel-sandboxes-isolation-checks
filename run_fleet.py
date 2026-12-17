"""12 small Floo sandboxes in parallel: create, exec concurrently, verify isolation, terminate.
Requires floo CLI, active org floo-org. Zero model calls."""
import concurrent.futures, hashlib, json, os, subprocess, time
FLOO = os.path.expanduser("~/.local/bin/floo")
APP = "perceptron-comparisons-1217"
N = 12
def run(args, timeout=180):
    t0 = time.perf_counter()
    p = subprocess.run([FLOO, "--json"] + args, capture_output=True, text=True, timeout=timeout)
    return round(time.perf_counter() - t0, 3), p
def main():
    _, p = run(["orgs", "list"])
    orgs = json.loads(p.stdout)["data"]["orgs"]
    cur = [o for o in orgs if o["current"]][0]
    assert cur["slug"] == "floo-org", cur["slug"]
    print("active org: floo-org", flush=True)
    def create_one(i):
        dt, p = run(["sandboxes", "create", "--app", APP, "--size", "small",
                     "--timeout", "600", "--keep-warm", "0", "--tag", "task=fleet-1217"])
        data = json.loads(p.stdout)
        assert data.get("success"), data
        return dt, data["data"].get("id") or data["data"].get("sandbox_id")
    t0 = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=N) as ex:
        created = list(ex.map(create_one, range(N)))
    create_wall = round(time.perf_counter() - t0, 3)
    creates = [c[0] for c in created]; sandboxes = [c[1] for c in created]
    print(f"created {N} in parallel, wall {create_wall}s", flush=True)
    code = (
        "import hashlib,os,time,json\n"
        "i=int(os.environ['IDX']); t0=time.time(); h=b'x'\n"
        "while time.time()-t0<2.0:\n"
        "    for _ in range(2000): h=hashlib.sha256(h).digest()\n"
        "os.makedirs('/work',exist_ok=True)\n"
        "open(f'/work/result-{i}.txt','w').write(f'token-{i}-{h.hex()[:16]}')\n"
        "neighbor=f'/work/result-{(i+1)%12}.txt'\n"
        "print(json.dumps({'i':i,'busy_s':round(time.time()-t0,3),"
        "'own_file':os.path.exists(f'/work/result-{i}.txt'),"
        "'neighbor_visible':os.path.exists(neighbor)}))\n"
    )
    def exec_one(i_sb):
        i, sb = i_sb
        dt, p = run(["sandboxes", "exec", sb, "--env", f"IDX={i}", "--", "python3", "-c", code])
        return {"i": i, "exec_wall_s": dt, "rc": p.returncode, "stdout": p.stdout.strip()[-300:], "stderr": p.stderr.strip()[-200:]}
    t0 = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=N) as ex:
        rows = list(ex.map(exec_one, enumerate(sandboxes)))
    parallel_wall = round(time.perf_counter() - t0, 3)
    terms = []
    for sb in sandboxes:
        dt, p = run(["sandboxes", "terminate", "--yes-i-know-this-destroys-data", sb])
        terms.append({"s": dt, "rc": p.returncode})
    out = {"org": "floo-org", "app": APP, "n": N, "size": "small (1 vCPU, 512 MiB)",
           "create_s": creates, "create_wall_s": create_wall, "parallel_exec_wall_s": parallel_wall,
           "sum_individual_exec_s": round(sum(r["exec_wall_s"] for r in rows), 3),
           "rows": rows, "terminate": terms}
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(out, open(os.path.join(here, "results.json"), "w"), indent=2)
    print(json.dumps({k: out[k] for k in ("create_s","create_wall_s","parallel_exec_wall_s","sum_individual_exec_s")}, indent=2))
    for r in rows: print(r)
if __name__ == "__main__":
    main()
