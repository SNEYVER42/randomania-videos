import sys
n=sys.argv[1];w=[x.split(' ')[:-2] for x in open('w/%s.txt'%n).read().split('|')]
print(' '.join('%d:%s'%(i,' '.join(a)) for i,a in enumerate(w)))
