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

def decrypt_with_key(message, key):
    decrypted = ''

    for char in message:
        if char.islower(): 
            decrypted += chr(ord('z') - (ord('z') - ord(char) + key) % 26) 
        elif char.isupper(): 
            decrypted += chr(ord('Z') - (ord('Z') - ord(char) + key) % 26)
        else:
            # spaces or non alphabetical
            decrypted += char

    return decrypted


def decrypt_without_key(message):
    for key in range(0, 25):
        print(f'\n\nKey {key} : {decrypt_with_key(message, key)}')
        
    '''
    Finds most common letter and uses that as 'e' to find the key
    '''
    # # dictionary of all letters and their frequency
    # alphabet = {chr(i): 0 for i in range(97, 123)}

    # # convert message to lowercase 
    # newMessage = message.lower()

    # # Get frequency of all the letters in the message
    # for char in newMessage:
    #     for letter in alphabet:
    #         if char == letter:
    #             alphabet[letter] += 1
    #             break

    # # find most common letter
    # mostCommon = 'a' # placeholder
    # for key, value in alphabet.items():
    #     if value > alphabet[mostCommon]:
    #         mostCommon = key

    # # find key
    # key = ord(mostCommon) - ord('e')
    # # decrypt message using the key
    # return encrypt(message, (key * -1))


print('1) Encrypt\n2) Decrypt with known key \n3) Decrypt without key')
option = int(input('Option: '))
message = str(input('Enter a message: '))
if option == 1:
    key = int(input('Enter the key: '))
    print(encrypt(message, key))
elif option == 2:
    key = int(input('Enter the key: '))
    print(decrypt_with_key(message, key))
else:
    decrypt_without_key(message)


#RQH YDULDWLRQ WR WKH VWDQGDUG FDHVDU FLSKHU LV ZKHQ WKH DOSKDEHW LV "NHBHG" EB XVLQJ D ZRUG. LQ WKH WUDGLWLRQDO YDULHWB, RQH FRXOG ZULWH WKH DOSKDEHW RQ WZR VWULSV DQG MXVW PDWFK XS WKH VWULSV DIWHU VOLGLQJ WKH ERWWRP VWULS WR WKH OHIW RU ULJKW. WR HQFRGH, BRX ZRXOG ILQG D OHWWHU LQ WKH WRS URZ DQG VXEVWLWXWH LW IRU WKH OHWWHU LQ WKH ERWWRP URZ. IRU D NHBHG YHUVLRQ, RQH ZRXOG QRW XVH D VWDQGDUG DOSKDEHW,EXW ZRXOG ILUVW ZULWH D ZRUG (RPLWWLQJ GXSOLFDWHG OHWWHUV) DQG WKHQ ZULWH WKH UHPDLQLQJ OHWWHUV RI WKH DOSKDEHW. IRU WKH HADPSOH EHORZ, L XVHG D NHB RI "UXPNLQ.FRP" DQG BRX ZLOO VHH WKDW WKH SHULRG LV UHPRYHG EHFDXVH LW LV QRW D OHWWHU. BRX ZLOO DOVR QRWLFH WKH VHFRQG "P" LV QRW LQFOXGHG EHFDXVH WKHUH ZDV DQ P DOUHDGB DQG BRX FDQ'W KDYH GXSOLFDWHV