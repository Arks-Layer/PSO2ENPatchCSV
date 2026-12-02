#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import csv
import os
import sys
import unicodedata
from export_rows import aligned_values, readcsv

if len(sys.argv) == 2:
	sys.exit(os.EX_NOINPUT)

POnice = [
	("\\\\u3000", '　'),
	("\\u3000", '　'),
	("\\\\\"", "\\\""),
	#("\"\\\"", "\"\\\\\""),
]


def poformat(input):
	inputl = input
	for i, o in POnice:
		outtext = inputl.replace(i, o)
		inputl = outtext
	if outtext == "\\":
		return "\\\\"
	return outtext


def badcheck(en, wc, powcf, poen, powc):
	if en == wc:
		return True
	if unicodedata.normalize('NFKC', en) == unicodedata.normalize('NFKC', wc):
		return True
	if en == powcf:
		return True
	if unicodedata.normalize('NFKC', en) == unicodedata.normalize('NFKC', powcf):
		return True
	if poen == powc:
		return True
	if unicodedata.normalize('NFKC', poen) == unicodedata.normalize('NFKC', powc):
		return True
	return False


ENcheckForce = False
err = 0
if sys.argv[1] == "en":
	ENcheckForce = True
itemlist = ["ui_accessories_text", "ui_charamake_parts"]
allowed_badcheck = {
	# Axis labels use the same Latin letters and punctuation in KO and EN.
	("ui_charamake_text_reb", "Coordinate_X#0", "X: $(0)", "X：$(0)"),
	("ui_charamake_text_reb", "Coordinate_Y#0", "Y: $(0)", "Y：$(0)"),
	("ui_charamake_text_reb", "Coordinate_Z#0", "Z: $(0)", "Z：$(0)"),
	# Name-only exclamations in KO can have the same spelling as EN.
	("st_051040", "st_051040_0140#0", "<%me>!", "<%me>！"),
	("st_051080", "st_051080_0010#0", "<%me>!?", "<%me>！？"),
	("st_056150", "st_056150_0210#0", "SORO!", "ＳＯＲＯーッ！"),
	("st_058185", "st_058180_0590#0", "<%me>!", "<%me>っ！"),
	("st_058187", "st_058180_0590#0", "<%me>!", "<%me>っ！"),
	("st_065119", "st_065110_0640#0", "<%me>!", "<%me>っ！"),
	("st_020790", "st_020790_0080#0", "<%me>!", "<%me>っ！"),
	("un_025000", "un_025000_0010#0", "……<%me>", "……<%me>君"),
	("ra_031010", "ra_031010_0140#0", "■■■■■■！　■■■■！", r"■■■■■■！\u3000■■■■！"),
	("st_020610", "st_020610_0160#0", "…<%me>.", "……<%me>。"),
	("st_020990", "st_020990_0380#0", "<%me>…!", "<%me>……！"),
	("st_037030", "st_037030_0010#0", "…<%me>.", "……<%me>。"),
	("st_037030_om", "st_037030_0010#0", "…<%me>.", "……<%me>。"),
}


for i in sys.argv[2:]:
	w = i.replace("JP/", "WC/")
	e = i.replace("JP/", "EN/")
	ENcheck = ENcheckForce
	JPcheck = False
	basename = os.path.splitext(os.path.basename(i))[0]
	skip = basename in itemlist
	JPCSV = readcsv(i)
	try:
		ENCSV = readcsv(e)
	except FileNotFoundError:
		ENCSV = JPCSV
	except csv.Error:
		if not skip:
			raise
		ENCSV = JPCSV
	try:
		WCCSV = readcsv(w)
	except FileNotFoundError:
		WCCSV = JPCSV
	except csv.Error:
		if not skip:
			raise
		WCCSV = JPCSV
	if JPCSV == WCCSV:
		JPcheck = True
		#if ENCSV == WCCSV:
		#	ENcheck = True
		#if ENcheck and JPcheck:
		#	continue
	for row, en_value, wc_value in zip(JPCSV, aligned_values(JPCSV, ENCSV, i), aligned_values(JPCSV, WCCSV, i)):
		ID = row[0]
		POID = poformat(ID)
		JP = row[1][1:-1]
		POJP = poformat(JP)
		EN = en_value[1:-1]
		POEN = poformat(EN)
		WC = wc_value[1:-1]
		POWC = poformat(WC)
		POWCF = POWC.replace("　", " ")
		#white-space
		print("")
		# #  translator-comments
		# #. extracted-comments
		# #: reference…
		print("#: {}:{}".format(basename, POID))
		# #, flag…
		print("#, no-c-format")
		# #| msgctxt previous-context
		print("#| msgctxt \"{}:{}\"".format(basename, POID))
		# #| msgid previous-untranslated-string
		print("#| msgid \"{}\"".format(POJP))
		# msgctxt context
		print("msgctxt \"{}:{}\"".format(basename, ID))
		if JPcheck:
			#msgid untranslated-string
			print("msgid \"{}\"".format(POJP))
			#msgstr translated-string
			print("msgstr \"\"")
		elif ENcheck and JP != WC:
			#msgid untranslated-string
			print("msgid \"{}\"".format(POJP))
			#msgstr translated-string
			print("msgstr \"{}\"".format(POWC))
		elif JP == WC or JP == POWCF:
			#msgid untranslated-string
			print("msgid \"{}\"".format(POEN))
			#msgstr translated-string
			print("msgstr \"\"")
		elif badcheck(EN, WC, POWCF, POEN, POWC):
			#msgid untranslated-string
			print("msgid \"{}\"".format(POEN))
			#msgstr translated-string
			print("msgstr \"\"")
			if not skip and (basename, ID, WC, JP) not in allowed_badcheck:
				print("{}:{} {} \"{}\" =~ \"{}\"".format(basename, x + 1, ID, WC, JP), file=sys.stderr)
				err = 1
		else:
			#msgid untranslated-string
			print("msgid \"{}\"".format(POEN))
			#msgstr translated-string
			print("msgstr \"{}\"".format(POWC))

sys.exit(err)
