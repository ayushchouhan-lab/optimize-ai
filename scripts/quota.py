#!/usr/bin/env python3
import argparse,json
p=argparse.ArgumentParser();p.add_argument('--used',type=float,required=True);p.add_argument('--days',type=int,required=True);p.add_argument('--reserve',type=float,default=20);a=p.parse_args()
if not 0<=a.used<=100 or not 0<=a.reserve<=100 or not 1<=a.days<=7:p.error('used/reserve 0–100; days 1–7')
r=100-a.used; print(json.dumps({'remaining_pp':r,'daily_discretionary_pp':round(max(0,r-a.reserve)/a.days,2),'reserve_shortfall_pp':max(0,a.reserve-r)},indent=2))
