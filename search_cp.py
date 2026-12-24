import itertools,sys,time
from ortools.sat.python import cp_model
n,k,target=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
m=k+2
edges=list(itertools.combinations(range(n),2)); ei={e:i for i,e in enumerate(edges)}
def X(a,b): return x[ei[tuple(sorted((a,b)))]]
model=cp_model.CpModel()
x=[model.NewBoolVar(f'x{i}') for i in range(len(edges))]
for S in itertools.combinations(range(n),m):
    ys=[]
    for v in S:
        y=model.NewBoolVar(f'y{S}_{v}'); ys.append(y)
        others=[u for u in S if u!=v]
        miss=(m-1)-k
        for bad in itertools.combinations(others,miss+1):
            model.AddBoolOr([y.Not()]+[X(v,u) for u in bad])
    model.AddBoolOr(ys)
model.Add(sum(x)<=target)
solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=float(sys.argv[4]) if len(sys.argv)>4 else 100
solver.parameters.num_search_workers=2
solver.parameters.log_search_progress=True
t0=time.time(); status=solver.Solve(model)
print('status',solver.StatusName(status),'time',time.time()-t0,flush=True)
if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    G=[edges[i] for i in range(len(edges)) if solver.Value(x[i])]
    print(len(G),G)
