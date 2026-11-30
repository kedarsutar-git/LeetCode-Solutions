class Solution:
    def maxFreqSum(self, s: str) -> int:
        a = 0
        e = 0
        ii = 0
        o = 0
        u = 0
        
        maxfrqvowels = 0
        for i in range(len(s)):
            if s[i]=="a":
                a += 1

            elif s[i] == "e":
                e += 1

            elif s[i] == "i":
                ii += 1

            elif s[i] == "o":
                o += 1

            elif s[i] == "u":
                u += 1

            maxfrqvowels = max(maxfrqvowels,a,e,ii,o,u)
        maxcon = 0
        b,c,d,f,g,h,j,k,l,m,n,p,q,r,ss,t,v,w,x,y,z = 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
        for i in range(len(s)):
            if s[i] == "b":
                b += 1

            elif s[i] == "c":
                c += 1

            elif s[i] =="d":
                d += 1

            elif s[i] =="f":
                f += 1

            elif s[i] =="g":
                g += 1

            elif s[i] == "h":
                h += 1

            elif s[i] == "j":
                j += 1
                
            elif s[i] == "k":
                k += 1

            elif s[i] == "l":
                l += 1

            elif s[i] == "m":
                m += 1

            elif s[i] == "n":
                n += 1

            elif s[i] == "p":
                p += 1

            elif s[i] == "q":
                q += 1

            elif s[i] == "r":
                r += 1

            elif s[i] == "s":
                ss += 1

            elif s[i] == "t":
                t += 1

            elif s[i] == "v":
                v += 1

            elif s[i] == "w":
                w += 1

            elif s[i] =="x":
                x += 1

            elif s[i] == "y":
                y += 1

            elif s[i] == "z":
                z += 1


        
            maxcon = max(maxcon,b,c,d,f,g,h,j,k,l,m,n,p,q,r,ss,t,v,w,x,y,z)

        return maxcon + maxfrqvowels
        