def encrypt(message, key):
    encrypted = '' 

    for char in message:
        if char.islower(): 
            # shift the character by the key, wrapping around the alphabet if needed
            encrypted += chr((ord(char) - ord('a') + key) % 26 + ord('a'))
        elif char.isupper(): 
            encrypted += chr((ord(char) - ord('A') + key) % 26 + ord('A'))
        else:
            # spaces or non alphabetical
            encrypted += char

    return encrypted

def decrypt(message):
    # Go through each possible key
    for key in range(0, 25):
        print(f'\n\nKey {key} : {encrypt(message, (key * -1))}')

print('1) Encrypt\n2) Decrypt with known key \n3) Decrypt without key')
option = int(input('Option: '))
message = str(input('Enter a message: '))
if option == 1:
    key = int(input('Enter the key: '))
    print(encrypt(message, key))
elif option == 2:
    key = int(input('Enter the key: '))
    # decrypting = encrypting with - key
    print(encrypt(message, (key * -1)))
else:
    decrypt(message)


# RQH YDULDWLRQ WR WKH VWDQGDUG FDHVDU FLSKHU LV ZKHQ WKH DOSKDEHW LV "NHBHG" EB XVLQJ D ZRUG. LQ WKH WUDGLWLRQDO YDULHWB, RQH FRXOG ZULWH WKH DOSKDEHW RQ WZR VWULSV DQG MXVW PDWFK XS WKH VWULSV DIWHU VOLGLQJ WKH ERWWRP VWULS WR WKH OHIW RU ULJKW. WR HQFRGH, BRX ZRXOG ILQG D OHWWHU LQ WKH WRS URZ DQG VXEVWLWXWH LW IRU WKH OHWWHU LQ WKH ERWWRP URZ. IRU D NHBHG YHUVLRQ, RQH ZRXOG QRW XVH D VWDQGDUG DOSKDEHW,EXW ZRXOG ILUVW ZULWH D ZRUG (RPLWWLQJ GXSOLFDWHG OHWWHUV) DQG WKHQ ZULWH WKH UHPDLQLQJ OHWWHUV RI WKH DOSKDEHW. IRU WKH HADPSOH EHORZ, L XVHG D NHB RI "UXPNLQ.FRP" DQG BRX ZLOO VHH WKDW WKH SHULRG LV UHPRYHG EHFDXVH LW LV QRW D OHWWHU. BRX ZLOO DOVR QRWLFH WKH VHFRQG "P" LV QRW LQFOXGHG EHFDXVH WKHUH ZDV DQ P DOUHDGB DQG BRX FDQ'W KDYH GXSOLFDWHV