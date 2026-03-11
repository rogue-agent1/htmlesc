#!/usr/bin/env python3
"""htmlesc - HTML entity encoder/decoder. Zero deps."""
import sys,html
def main():
    if len(sys.argv)<2:print('Usage: htmlesc.py <encode|decode> [text]');sys.exit(1)
    cmd=sys.argv[1]
    text=' '.join(sys.argv[2:]) if len(sys.argv)>2 else sys.stdin.read()
    if cmd=='encode':print(html.escape(text))
    elif cmd=='decode':print(html.unescape(text))
if __name__=='__main__':main()
