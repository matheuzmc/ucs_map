import math
def tile(lon,lat,z):
 n=2**z
 return (lon+180)*n/360,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)*n/2
def lonlat(x,y,z):
 n=2**z
 return x/n*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*y/n))))
