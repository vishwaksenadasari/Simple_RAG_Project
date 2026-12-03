def create_chunks(text:str, chunk_size: int = 2000, overlap: int = 200):
    if chunk_size<0:
        raise ValueError("chunk size shouldn't be less than 0")
    if overlap<0 or overlap>=chunk_size:
        raise ValueError("overlap must be between 0 and chunk size")

    chunks=[]

    start=0

    while start<len(text):
        end= min(start+chunk_size,len(text))

        chunk=text[start:end].strip()

        if chunk:
            chunks.append(chunk)
        start += chunk_size-overlap
    return chunks