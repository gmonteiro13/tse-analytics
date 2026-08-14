import argparse
from extract import ExtractFromZip
from downloader import DownloadTSE

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download e extração de arquivos do TSE")
    parser.add_argument("--start-year", '-s', type=int, default=2000, help="Ano inicial para download (padrão: 2000)")
    parser.add_argument("--end-year", '-e', type=int, default=2025, help="Ano final para download (padrão: 2025)")
    parser.add_argument("--extract", '-x', action='store_true', help="Extrair arquivos após o download")
    args = parser.parse_args()

    downloader = DownloadTSE()
    downloader.download_all_years(args.start_year, args.end_year)

    if args.extract:
        extractor = ExtractFromZip(zip_file_path=None, extract_to="data")  # zip_file_path will be set later
        for year in range(args.start_year, args.end_year + 1, 2):
            zip_file_path = f"data/{year}/consulta_cand_{year}.zip"
            extractor.zip_file_path = zip_file_path
            extractor.extract_year(year)