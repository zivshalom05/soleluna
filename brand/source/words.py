from mark import *
def wordmark(size, x, y, track=.2, weight=500, amp='italic', case='upper', anchor='middle'):
    a,b=('SOLE','LUNA') if case=='upper' else ('sole','luna')
    sp=size*track
    d1,w1=text_path(a,CG,weight,size,track=track)
    if amp=='italic': da,wa=text_path('&',CGI,weight-50,size*1.02)
    else: da,wa=text_path('&',CG,weight,size)
    d2,w2=text_path(b,CG,weight,size,track=track)
    gap=sp*1.6 if case=='upper' else size*.12
    total=w1+gap+wa+gap+w2
    x0=x-total/2 if anchor=='middle' else x
    return (f'<path transform="translate({x0:.2f},{y})" d="{d1}"/>'
            f'<path transform="translate({x0+w1+gap:.2f},{y})" d="{da}"/>'
            f'<path transform="translate({x0+w1+gap+wa+gap:.2f},{y})" d="{d2}"/>'), total
