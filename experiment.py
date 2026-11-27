import numpy as np
from common import *

def simulate(arrivals,capacity,wait):
    at=0;free=0.;latencies=[];batches=[]
    while at<len(arrivals):
        ready=max(free,float(arrivals[at]));deadline=max(ready,float(arrivals[at])+wait)
        available=int(np.searchsorted(arrivals,deadline,side='right'));end=min(at+capacity,available)
        if end-at==capacity:start=max(ready,float(arrivals[end-1]))
        else:start=deadline
        finish=start+.8+.3*(end-at);latencies.extend((finish-arrivals[at:end]).tolist());batches.append(end-at);free=finish;at=end
    return {'p50_latency':float(np.quantile(latencies,.5)),'p95_latency':float(np.quantile(latencies,.95)),'completed':len(latencies),'elapsed_simulated':free-float(arrivals[0]),'batches':len(batches),'mean_batch_size':float(np.mean(batches))}
def run():
    arrivals=np.cumsum(rng(71).exponential(.6,250));single=simulate(arrivals,1,0);batched=simulate(arrivals,4,.8)
    return {'single':single,'batch_4':batched,'checks':[check(single['completed']==batched['completed']==250,'Every synthetic request completes once'),check(batched['mean_batch_size']<=4,'Batch capacity enforced')],
            'scope':'Discrete-event batching simulation with declared .8+.3*batch service cost, not actual inference latency, serving throughput or measured hardware performance.'}
