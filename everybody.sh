# Everybody gets this one.
N=checker; G=rg-a09-lab; Q=--only-show-errors
az containerapp revision activate -n $N -g $G --revision $1 $Q -o none
az containerapp ingress traffic set -n $N -g $G $Q \
  --revision-weight $1=100 -o table
