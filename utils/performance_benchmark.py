import time
from utils.content_normalizer import ContentNormalizer


def  benchmark_normalizer(sample_text: str, iterations: int = 1000):
    normalizer = ContentNormalizer()

    start_time = time.perf_counter()

    for _ in range(iterations):
        normalizer.normalize('.prg', sample_text)

    end_time = time.perf_counter()

    print(f'tempo total:{end_time-start_time}')
    print(f'tempo medio por execucao:{(end_time-start_time)/iterations}')

