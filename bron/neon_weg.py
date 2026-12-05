import cv2, numpy as np
def remove(src, dst, box, keep=(), warm=10, lum=40):
    img=cv2.imread(src); h,w=img.shape[:2]
    x0,y0,x1,y1=[int(v*s) for v,s in zip(box,(w,h,w,h))]
    b,g,r=[img[:,:,i].astype(int) for i in range(3)]
    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype(int)
    m=(((r-b)>warm)&(gray>lum))|(gray>95)
    mm=np.zeros((h,w),np.uint8); mm[y0:y1,x0:x1]=m[y0:y1,x0:x1].astype(np.uint8)*255
    mm=cv2.morphologyEx(mm,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    mm=cv2.dilate(mm,np.ones((9,9),np.uint8))
    for k in keep:
        a,bb,c,d=[int(v*s) for v,s in zip(k,(w,h,w,h))]; mm[bb:d,a:c]=0
    mm[:y0,:]=0; mm[y1:,:]=0; mm[:,:x0]=0; mm[:,x1:]=0
    out=cv2.inpaint(img,mm,9,cv2.INPAINT_TELEA)
    # soften: add slight noise to match grain
    noise=np.random.normal(0,2.2,img.shape).astype(np.int16)
    o=out.astype(np.int16); o[mm>0]+=noise[mm>0]; out=np.clip(o,0,255).astype(np.uint8)
    cv2.imwrite(dst,out,[cv2.IMWRITE_JPEG_QUALITY,95]); cv2.imwrite(dst+'.mask.png',mm)
U='/mnt/user-data/uploads/'
remove(U+'4fc647a5-image.jpg','/tmp/edit/squat-coach.jpg',(0.64,0.17,1.0,0.47),keep=[(0.55,0.25,0.66,0.40)])
remove(U+'cc319f65-image.jpg','/tmp/edit/back-press.jpg',(0.0,0.0,0.50,0.40),keep=[(0.30,0.33,0.50,0.40)])
