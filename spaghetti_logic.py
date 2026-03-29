def log_results(results):
    """Sonuçları log dosyasına kaydeder."""
    with open("log.txt", "a") as f:
        f.write(str(results) + "\n")

def process_data(data):
    """Veriyi işler ve fonksiyonlara bölünmüş temiz kod sunar."""
    processed_res = []
    for d in data:
        val = d * 1.15
        print(f"Total: {val:.2f}")
        processed_res.append(val)
    
    log_results(processed_res)
    return processed_res