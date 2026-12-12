#!/bin/sh
set -e
dest=Variant228
mkdir -p $dest/Tools $dest/Evidence $dest/tmp
cp Tools/{build,kinematics,check,plates,verify,slice}.py $dest/Tools/
cp Evidence/EP.json $dest/Evidence/
cd $dest
py=../.venv/bin/python
$py Tools/build.py >tmp/build.log
$py Tools/kinematics.py >Validation/kinematics.txt
$py Tools/check.py >Validation/Mesh-tests.txt
$py Tools/plates.py >tmp/plates.log
$py Tools/slice.py '' >tmp/slice.log
$py Tools/verify.py >tmp/verify.log
