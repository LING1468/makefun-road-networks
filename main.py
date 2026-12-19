import sys,heapq,os,glob
def solve(data):
    nums=list(map(int,data.split()))
    if not nums:return ""
    it=iter(nums);T=next(it);out=[]
    for _ in range(T):
        try:N=next(it);M=next(it);S=next(it)
        except StopIteration:break
        hubs=[next(it) for _ in range(S)]
        adj=[[] for _ in range(N)]
        for _ in range(M):
            u=next(it);v=next(it);w=next(it)
            if 0<=u<N and 0<=v<N:adj[u].append((v,w))
        # multi-source Dijkstra with local refs for speed
        INF=10**18;dist=[INF]*N;pq=[];push=heapq.heappush;pop=heapq.heappop
        for h in hubs:
            if 0<=h<N and dist[h]>0:dist[h]=0;pq.append((0,h))
        heapq.heapify(pq)
        while pq:
            d,u=pop(pq)
            if d!=dist[u]:continue
            for v,w in adj[u]:
                nd=d+w
                if nd<dist[v]:dist[v]=nd;push(pq,(nd,v))
        cnt=0;s=0
        for d in dist:
            if d<INF:cnt+=1;s+=d
        out.append(f"{cnt} {s}")
    return "\n".join(out)+("\n" if out else "")
def main():
    files=sorted(glob.glob("/input/*.in"))
    if files and os.path.isdir("/output"):
        for f in files:
            with open(f) as fh:data=fh.read()
            name=os.path.basename(f)[:-3]+".out"
            with open(os.path.join("/output",name),"w") as fh:fh.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.read()))
if __name__=="__main__":main()
