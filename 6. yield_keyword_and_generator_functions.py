# Data engineering scenario: Processing large CSV file in chunks
def read_large_file_chunks(file_path, chunk_size=100):
    """Generator to read large file in chunks"""
    chunk = []
    with open(file_path, "r") as file:
        for line_num, line in enumerate(file, 1):
            chunk.append(line.strip())
            if line_num % chunk_size == 0:
                yield chunk
                chunk = []
        if chunk:  # Yield remaining lines
            yield chunk
