import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta
import os

# =====================================================================
# 1. 업데이트할 전체 지수 및 파일 경로 리스트 (여기에 추가되었습니다!)
# =====================================================================
assets_to_update = [
    # 북미
    {"file_path": "stock/[US]S&P500/#0 S&P 500 HD Total.csv", "ticker": "^GSPC"},
    {"file_path": "stock/[US]Dow Jones Industrial Average/#0 Dow Jones Industrial Average HD Total.csv", "ticker": "^DJI"},
    {"file_path": "stock/[US]NASDAQ/#0 NASDAQ Composite HD Total.csv", "ticker": "^IXIC"},
    {"file_path": "stock/[US]RUSSELL 2000/#0 US Small Cap 2000 HD Total.csv", "ticker": "^RUT"},
    {"file_path": "stock/[US]S&P500 VIX/#0 CBOE Volatility Index HD Total.csv", "ticker": "^VIX"},
    {"file_path": "stock/[Canada]S&P_TSX/#0 S&P_TSX Composite HD Total.csv", "ticker": "^GSPTSE"},
    
    # 중남미
    {"file_path": "stock/[Mexico]S&P_BMV IPC/#0 S&P_BMV IPC HD Total.csv", "ticker": "^MXX"},
    {"file_path": "stock/[Brazil]Bovespa/#0 Bovespa HD Total.csv", "ticker": "^BVSP"},

    # 유럽
    {"file_path": "stock/[UK]FTSE 100/#0 FTSE 100 HD Total.csv", "ticker": "^FTSE"},
    {"file_path": "stock/[germany]DAX/#0 DAX HD Total.csv", "ticker": "^GDAXI"},
    {"file_path": "stock/[France]CAC 40/#0 CAC 40 HD Total.csv", "ticker": "^FCHI"},
    {"file_path": "stock/[EURO]Euro Stoxx 50/#0 Euro Stoxx 50 HD Total.csv", "ticker": "^STOXX50E"},
    {"file_path": "stock/[Italy]FTSE MIB/#0 FTSE MIB HD Total.csv", "ticker": "FTSEMIB.MI"},
    {"file_path": "stock/[Spain]IBEX 35/#0 IBEX 35 HD Total.csv", "ticker": "^IBEX"},
    {"file_path": "stock/[Netherlands]AEX (AEX)/#0 AEX HD Total.csv", "ticker": "^AEX"},
    {"file_path": "stock/[Swiss]SMI/#0 SMI HD Total.csv", "ticker": "^SSMI"},
    {"file_path": "stock/[Sweden]OMX Stockholm 30/#0 OMX Stockholm 30 HD Total.csv", "ticker": "^OMX"},
    {"file_path": "stock/[Denmark]OMX Copenhagen 25/#0 OMX Copenhagen 25 HD Total.csv", "ticker": "^OMXC25"},
    {"file_path": "stock/[Austria]ATX/#0 ATX HD Total.csv", "ticker": "^ATX"},
    {"file_path": "stock/[Belgium]BEL 20/#0 BEL 20 HD Total.csv", "ticker": "^BFX"},
    {"file_path": "stock/[Portugal]PSI/#0 PSI HD Total.csv", "ticker": "PSI20.LS"},

    # 아시아 및 태평양
    {"file_path": "stock/[Korea]KOSPI/#0 KOSPI HD Total.csv", "ticker": "^KS11"},
    {"file_path": "stock/[Japan]NIKKEI 225/#0 Nikkei 225 HD Total.csv", "ticker": "^N225"},
    {"file_path": "stock/[Hong kong]Hang Seng/#0 Hang Seng HD Total.csv", "ticker": "^HSI"},
    {"file_path": "stock/[Taiwan]Taiwan Weighted/#0 Taiwan Weighted HD Total.csv", "ticker": "^TWII"},
    {"file_path": "stock/[China]Shanghai Composite/#0 Shanghai Composite HD Total.csv", "ticker": "000001.SS"},
    {"file_path": "stock/[China]SZSE Component/#0 SZSE Component HD Total.csv", "ticker": "399001.SZ"},
    {"file_path": "stock/[India]Nifty 50/#0 Nifty 50 HD Total.csv", "ticker": "^NSEI"},
    {"file_path": "stock/[Australia]S&P_ASX 200/#0 S&P_ASX 200 HD Total.csv", "ticker": "^AXJO"},
    {"file_path": "stock/[Jakarta]Jakarta Stock Exchange Composite Index/#0 Jakarta Stock Exchange Composite Index HD Total.csv", "ticker": "^JKSE"},
    {"file_path": "stock/[Thailand]Thailand SET Index/#0 SET Index HD Total.csv", "ticker": "^SET.BK"},
    {"file_path": "stock/[Philippines]PSEi Compositex/#0 PSEi Composite HD Total.csv", "ticker": "PSEI.PS"},

    # 중동 및 기타
    {"file_path": "stock/[Israel]TA 35/#0 TA 35 HD Total.csv", "ticker": "TA35.TA"}, 
    {"file_path": "stock/[Turkiye]BIST 100/#0 BIST 100 HD Total.csv", "ticker": "XU100.IS"},
    {"file_path": "stock/[Saudi Arabia]Tadawul All Share Index/#0 Tadawul All Share HD Total.csv", "ticker": "^TASI.SR"},
]

# =====================================================================
# 2. 업데이트를 수행하는 함수 
# =====================================================================
def update_index_data(master_file, ticker):
    # 파일 경로에서 보기 좋게 자산 이름만 추출 (예: 'S&P 500 HD')
    asset_name = os.path.basename(master_file).replace("#0 ", "").replace(" Total.csv", "")
    
    try:
        df_master = pd.read_csv(master_file, index_col='Date', parse_dates=True, thousands=',')
    except FileNotFoundError:
        print(f"[{asset_name}] 오류: 파일을 찾을 수 없습니다. 경로를 확인해주세요: {master_file}")
        return
    
    last_date = df_master.index.max()
    start_date = last_date + timedelta(days=1)
    end_date = datetime.today() - timedelta(days=1)
    
    if start_date > end_date:
        print(f"[{asset_name}] 마지막 데이터({last_date.strftime('%Y-%m-%d')}): 이미 최신 상태입니다.")
        return

    print(f"[{asset_name}] {start_date.strftime('%Y-%m-%d')} ~ 오늘까지의 빈 공백 데이터를 수집합니다...")
    
    # progress=False를 넣어 수집 중 진행바가 지저분하게 뜨는 것을 막습니다.
    new_data = yf.download(ticker, start=start_date.strftime('%Y-%m-%d'), end=(end_date + timedelta(days=1)).strftime('%Y-%m-%d'), progress=False)
    
    if new_data.empty:
        print(f"[{asset_name}] 추가할 새로운 데이터가 없습니다 (주말/공휴일 등).")
        print("-" * 50)
        return
    
    # yfinance가 ('Close', '^GSPC') 처럼 2단으로 가져오면 뒤에 있는 티커명을 날려버립니다.
    if isinstance(new_data.columns, pd.MultiIndex):
        new_data.columns = new_data.columns.droplevel(1)

    # 컬럼명 정리 및 변동률(Change %) 계산
    new_data.rename(columns={'Close': 'Price', 'Volume': 'Vol.'}, inplace=True)
    new_data['Change %'] = new_data['Price'].pct_change() * 100
    
    last_price = df_master.loc[last_date, 'Price']
    if isinstance(last_price, pd.Series): 
        last_price = last_price.iloc[0]
        
    new_data.iloc[0, new_data.columns.get_loc('Change %')] = ((new_data['Price'].iloc[0] - float(last_price)) / float(last_price)) * 100
    
    new_data['Change %'] = new_data['Change %'].apply(lambda x: f"{x:.2f}%")
    new_data = new_data[['Price', 'Open', 'High', 'Low', 'Vol.', 'Change %']]

    # 기존 데이터와 새 데이터 병합
    df_updated_master = pd.concat([df_master, new_data])
    df_updated_master = df_updated_master[~df_updated_master.index.duplicated(keep='last')]
    df_updated_master.sort_index(ascending=False, inplace=True) 
    
    df_updated_master.index = df_updated_master.index.strftime('%m/%d/%Y')
    df_updated_master.index.name = 'Date'
    
    # 덮어쓰기 저장
    df_updated_master.to_csv(master_file)
    print(f"[{asset_name}] 성공! {len(new_data)}일치의 데이터가 추가되었습니다.")
    print("-" * 50)

# =====================================================================
# 3. 전체 자동화 실행 부분 (여기가 핵심입니다)
# =====================================================================
if __name__ == "__main__":
    print("=== 데이터 자동 업데이트를 시작합니다 ===")
    
    # 위에 선언한 assets_to_update 리스트에서 하나씩 꺼내어 업데이트 함수를 실행합니다.
    for asset in assets_to_update:
        update_index_data(master_file=asset["file_path"], ticker=asset["ticker"])
        
    print("=== 모든 데이터 업데이트가 완료되었습니다! ===")
