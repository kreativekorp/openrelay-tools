#!/usr/bin/env python

from __future__ import print_function
from puadata import DataParser
import sys

def main(args):
	print('The unicodedata.py tool is deprecated and will be removed in the future.', file=sys.stderr)
	print('Instead use the puadata.py tool with the -u flag.', file=sys.stderr)
	p = DataParser()
	p.parseArgs(args)
	p.processFiles()
	if p.actions:
		p.processActions()
	else:
		p.printUnicodeData()

if __name__ == '__main__':
	main(sys.argv[1:])
