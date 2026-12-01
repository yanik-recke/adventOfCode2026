source .env

if [ ${#1} -eq 1 ]
then
    day="0${1}"
else
    day=$1
fi

mkdir -p $day
curl https://adventofcode.com/2026/day/$1/input --cookie "session=${SESSION}" > $day/input.txt
