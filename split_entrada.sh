#!/usr/bin/bash
mkdir -p splits
split -l 3 -d acceso.log splits/part_ --additional-suffix=.txt