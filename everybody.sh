# Everybody gets this one:  bash everybody.sh checker--v10
N=checker; G=rg-a09-lab; Q=--only-show-errors
az containerapp revision activate -n $N -g $G --revision $1 \
  -o none 2>/dev/null || echo "$1 is awake already"
az containerapp ingress traffic set -n $N -g $G $Q \
  --revision-weight $1=100 -o table
