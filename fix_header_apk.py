# FIX HEADER APK
# @reezcode

import sys

def fix_zip(apk_path):
    with open(apk_path, 'rb') as f:
        data = bytearray(f.read())

    # ZIP Local File Header Signature: 0x04034b50 (Little Endian) -> 50 4B 03 04
    # ZIP Central Directory Header Signature: 0x02014b50 (Little Endian) -> 50 4B 01 02
    
    local_count = 0
    central_count = 0
    i = 0
    
    while i < len(data) - 4:
        # Fix Local File Header "PK\x03\x04"
        if data[i:i+4] == b'\x50\x4b\x03\x04':
            # General Purpose Bit Flag at offset +6
            flag_offset = i + 6
            if flag_offset < len(data):
                flag_byte = data[flag_offset]
                
                # Check if Bit 0 (Encrypted) is set
                if flag_byte & 1:
                    # Clear bit 0
                    data[flag_offset] = flag_byte & ~1
                    local_count += 1
        
        # Fix Central Directory Header "PK\x01\x02"
        elif data[i:i+4] == b'\x50\x4b\x01\x02':
            # General Purpose Bit Flag at offset +8 for Central Directory
            flag_offset = i + 8
            if flag_offset < len(data):
                flag_byte = data[flag_offset]
                
                # Check if Bit 0 (Encrypted) is set
                if flag_byte & 1:
                    # Clear bit 0
                    data[flag_offset] = flag_byte & ~1
                    central_count += 1
        
        i += 1

    total_count = local_count + central_count
    
    if total_count > 0:
        new_name = apk_path.replace(".apk", "_fixed.apk")
        with open(new_name, 'wb') as f:
            f.write(data)
        print(f"[+] Berhasil memperbaiki {local_count} Local Header + {central_count} Central Directory flags.")
        print(f"[+] Total: {total_count} fake encryption flags fixed.")
        print(f"[+] File disimpan sebagai: {new_name}")
    else:
        print("[-] Tidak ditemukan flag enkripsi palsu. Masalah mungkin lain.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python fix_zip.py target.apk")
    else:
        fix_zip(sys.argv[1])