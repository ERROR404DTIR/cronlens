#!/usr/bin/env python3
"""Explain classic five-field cron schedules."""
import argparse,datetime as dt,sys
F=[("minute",0,59),("hour",0,23),("day",1,31),("month",1,12),("weekday",0,7)]
def vals(s,lo,hi):
 o=set()
 for p in s.split(","):
  b=p.split("/");base=b[0];step=int(b[1]) if len(b)==2 else 1
  if len(b)>2 or step<1:raise ValueError("invalid step")
  if base=="*":a,z=lo,hi
  elif "-" in base:a,z=map(int,base.split("-",1))
  else:a=z=int(base)
  if a<lo or z>hi or a>z:raise ValueError(f"expected {lo}..{hi}")
  o.update(range(a,z+1,step))
 return o
def parse(e):
 f=e.split()
 if len(f)!=5:raise ValueError("expected five fields")
 return [vals(x,lo,hi) for x,(_,lo,hi) in zip(f,F)]
def match(t,s):
 d=(t.weekday()+1)%7
 return t.minute in s[0] and t.hour in s[1] and t.day in s[2] and t.month in s[3] and (d in s[4] or d==0 and 7 in s[4])
def upcoming(e,n=5,now=None):
 s=parse(e);cur=(now or dt.datetime.now()).replace(second=0,microsecond=0);o=[]
 for i in range(1,60*24*366):
  t=cur+dt.timedelta(minutes=i)
  if match(t,s):
   o.append(t)
   if len(o)>=n:return o
 raise ValueError("no match within one year")
def test():
 assert match(dt.datetime(2026,12,7,9),parse("0 9 * * 1"))
 assert len(upcoming("*/15 * * * *",3,dt.datetime(2026,1,1)))==3
 try:parse("* *")
 except ValueError:pass
 else:raise AssertionError()
 print("cronlens self-test: OK")
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("expression",nargs="?");p.add_argument("-n",type=int,default=5);p.add_argument("--self-test",action="store_true");a=p.parse_args()
 if a.self_test:test();return 0
 if not a.expression:p.error("provide a cron expression")
 try:
  s=parse(a.expression)
  for (name,_,_),v in zip(F,s):print(name+": "+", ".join(map(str,sorted(v))))
  print("Next runs:")
  for t in upcoming(a.expression,a.n):print(t.isoformat(sep=" "))
 except ValueError as e:print("error:",e,file=sys.stderr);return 2
 return 0
if __name__=="__main__":sys.exit(main())
