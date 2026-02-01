import os

def find_large_files(directory, threshold_mb=100):
    threshold_bytes = threshold_mb * 1024 * 1024
    large_files = []

    print(f"{directory} 내에서 {threshold_mb}MB 초과 파일을 검색합니다...")

    for root, dirs, files in os.walk(directory):
        for file in files:
            filepath = os.path.join(root, file)
            try:
                # 심볼릭 링크 제외, 실제 파일 크기 확인
                file_size = os.path.getsize(filepath)
                if file_size > threshold_bytes:
                    size_mb = file_size / (1024 * 1024)
                    large_files.append((filepath, size_mb))
            except OSError:
                continue

    return large_files

if __name__ == "__main__":
    # src 폴더 경로 입력
    src_path = '/home/tony/Downloads/motion_planning_course' 
    results = find_large_files(src_path)

    if results:
        print(f"\n{'File Path':<60} | {'Size (MB)':<10}")
        print("-" * 75)
        for path, size in sorted(results, key=lambda x: x[1], reverse=True):
            print(f"{path:<60} | {size:>8.2f} MB")
    else:
        print("\n100MB를 초과하는 파일이 없습니다. 일반 push가 가능합니다.")