#!/bin/bash
tail -n +2 ../../Sanpham/Doanhthu/doanhso.csv | awk -F',' '{sum += $2} END {print sum}'
