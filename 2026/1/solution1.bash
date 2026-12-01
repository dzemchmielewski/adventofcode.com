cat input-1.txt  | sort | uniq -c | sort | tail -n 3 | awk '{print $2}' | xargs | awk '{print $1*$2*$3}'
