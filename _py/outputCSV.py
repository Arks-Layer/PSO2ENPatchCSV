#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import csv
import os
import sys
from export_rows import aligned_values, readcsv

if len(sys.argv) <= 2:
	sys.exit(os.EX_NOINPUT)


csvout = csv.writer(sys.stdout, quoting=csv.QUOTE_NONNUMERIC)
for i in sys.argv[2:]:
	w = i.replace("JP/", "WC/")
	e = i.replace("JP/", "EN/")
	JPCSV = readcsv(i)
	try:
		ENCSV = readcsv(e)
	except FileNotFoundError:
		ENCSV = JPCSV
	WCCSV = readcsv(w)
	basename = os.path.splitext(os.path.basename(i))[0]
	for row, en_value, wc_value in zip(JPCSV, aligned_values(JPCSV, ENCSV, i), aligned_values(JPCSV, WCCSV, i)):
		ID = row[0]
		JP = row[1][1:-1]
		EN = en_value[1:-1]
		WC = wc_value[1:-1]
		csvout.writerow([basename, ID, JP, EN, WC, JP == EN, JP != EN and EN == WC, JP == WC])
