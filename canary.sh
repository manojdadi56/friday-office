# Five of a hundred customers get the new checker.
N=checker; G=rg-a09-lab; Q=--only-show-errors
az containerapp update -n $N -g $G $Q -o none \
  --image shipshelf4819.azurecr.io/checker:$1 \
  --revision-suffix $2
az containerapp ingress traffic set -n $N -g $G $Q \
  --revision-weight $(cat good.txt)=95 $N--$2=5 -o table
