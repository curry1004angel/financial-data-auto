import os
import pandas as pd
import yfinance as yf
from datetime import datetime

# 1. 모든 자산 리스트 (초기화 스크립트와 완벽히 동일)
assets = [
    # --- 주식 (북미 & 남미) ---
    {"category": "주식", "region": "북미 & 남미", "folder": "[US]S&P 500", "name": "S&P 500", "ticker": "^GSPC"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[US]S&P 500 TR", "name": "S&P 500 TR", "ticker": "^SP500TR"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[US]Dow Jones", "name": "Dow Jones", "ticker": "^DJI"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[US]NASDAQ", "name": "NASDAQ", "ticker": "^IXIC"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[US]Russell 2000", "name": "Russell 2000", "ticker": "^RUT"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[US]VIX", "name": "VIX", "ticker": "^VIX"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[Canada]S&P TSX", "name": "S&P TSX", "ticker": "^GSPTSE"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[Brazil]Bovespa", "name": "Bovespa", "ticker": "^BVSP"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[Mexico]IPC", "name": "Mexico IPC", "ticker": "^MXX"},

    # --- 주식 (아시아 & 태평양) ---
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[Korea]KOSPI", "name": "KOSPI", "ticker": "^KS11"},
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[Korea]KOSDAQ", "name": "KOSDAQ", "ticker": "^KQ11"},
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[Japan]Nikkei 225", "name": "Nikkei 225", "ticker": "^N225"},
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[China]Shanghai Comp", "name": "Shanghai Comp", "ticker": "000001.SS"},
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[China]SZSE Comp", "name": "SZSE Comp", "ticker": "399001.SZ"},
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[Hong Kong]Hang Seng", "name": "Hang Seng", "ticker": "^HSI"},
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[Taiwan]Weighted", "name": "Taiwan Weighted", "ticker": "^TWII"},
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[India]Nifty 50", "name": "Nifty 50", "ticker": "^NSEI"},
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[Australia]ASX 200", "name": "ASX 200", "ticker": "^AXJO"},
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[New Zealand]NZ50", "name": "NZ50", "ticker": "^NZ50"},
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[Indonesia]Jakarta JCI", "name": "Jakarta JCI", "ticker": "^JKSE"},
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[Thailand]SET", "name": "Thailand SET", "ticker": "^SET.BK"},
    {"category": "주식", "region": "아시아 & 태평양", "folder": "[Philippines]PSEi", "name": "Philippines PSEi", "ticker": "PSEI.PS"},

    # --- 주식 (유럽) ---
    {"category": "주식", "region": "유럽", "folder": "[Europe]Euro Stoxx 50", "name": "Euro Stoxx 50", "ticker": "^STOXX50E"},
    {"category": "주식", "region": "유럽", "folder": "[UK]FTSE 100", "name": "FTSE 100", "ticker": "^FTSE"},
    {"category": "주식", "region": "유럽", "folder": "[Germany]DAX", "name": "DAX", "ticker": "^GDAXI"},
    {"category": "주식", "region": "유럽", "folder": "[France]CAC 40", "name": "CAC 40", "ticker": "^FCHI"},
    {"category": "주식", "region": "유럽", "folder": "[Italy]FTSE MIB", "name": "FTSE MIB", "ticker": "FTSEMIB.MI"},
    {"category": "주식", "region": "유럽", "folder": "[Spain]IBEX 35", "name": "IBEX 35", "ticker": "^IBEX"},
    {"category": "주식", "region": "유럽", "folder": "[Switzerland]SMI", "name": "Swiss SMI", "ticker": "^SSMI"},
    {"category": "주식", "region": "유럽", "folder": "[Netherlands]AEX", "name": "Netherlands AEX", "ticker": "^AEX"},
    {"category": "주식", "region": "유럽", "folder": "[Sweden]OMXS30", "name": "Sweden OMXS30", "ticker": "^OMX"},
    {"category": "주식", "region": "유럽", "folder": "[Denmark]OMXC25", "name": "Denmark OMXC25", "ticker": "^OMXC25"},
    {"category": "주식", "region": "유럽", "folder": "[Austria]ATX", "name": "Austria ATX", "ticker": "^ATX"},
    {"category": "주식", "region": "유럽", "folder": "[Belgium]BEL 20", "name": "Belgium BEL 20", "ticker": "^BFX"},
    {"category": "주식", "region": "유럽", "folder": "[Hungary]BUX", "name": "Hungary BUX", "ticker": "^BUX"},

    # --- 주식 (중동, 아프리카 & 기타) ---
    {"category": "주식", "region": "중동, 아프리카 & 기타", "folder": "[Israel]TA 35", "name": "Israel TA 35", "ticker": "TA35.TA"},
    {"category": "주식", "region": "중동, 아프리카 & 기타", "folder": "[Saudi Arabia]Tadawul", "name": "Saudi Tadawul", "ticker": "^TASI.SR"},
    {"category": "주식", "region": "중동, 아프리카 & 기타", "folder": "[Turkiye]BIST 100", "name": "Turkiye BIST 100", "ticker": "XU100.IS"},
    {"category": "주식", "region": "중동, 아프리카 & 기타", "folder": "[Pakistan]KSE100", "name": "Pakistan KSE100", "ticker": "^KSE"},

    # --- 주식 (글로벌 종합) ---
    {"category": "주식", "region": "글로벌 종합", "folder": "[World]MSCI World", "name": "MSCI World", "ticker": "URTH"},
    {"category": "주식", "region": "글로벌 종합", "folder": "[World]MSCI Emerging Markets", "name": "Emerging Markets", "ticker": "EEM"},

    # --- 원자재 ---
    {"category": "원자재", "folder": "[Commodity]WTI Crude Oil", "name": "WTI Crude Oil", "ticker": "CL=F"},
    {"category": "원자재", "folder": "[Commodity]Brent Oil", "name": "Brent Oil", "ticker": "BZ=F"},
    {"category": "원자재", "folder": "[Commodity]Natural Gas", "name": "Natural Gas", "ticker": "NG=F"},
    {"category": "원자재", "folder": "[Commodity]Gold", "name": "Gold", "ticker": "GC=F"},
    {"category": "원자재", "folder": "[Commodity]Silver", "name": "Silver", "ticker": "SI=F"},
    {"category": "원자재", "folder": "[Commodity]Copper", "name": "Copper", "ticker": "HG=F"},
    {"category": "원자재", "folder": "[Commodity]Platinum", "name": "Platinum", "ticker": "PL=F"},
    {"category": "원자재", "folder": "[Commodity]Palladium", "name": "Palladium", "ticker": "PA=F"},
    {"category": "원자재", "folder": "[Commodity]Corn", "name": "Corn", "ticker": "ZC=F"},
    {"category": "원자재", "folder": "[Commodity]Wheat", "name": "Wheat", "ticker": "ZW=F"},
    {"category": "원자재", "folder": "[Commodity]Soybean", "name": "Soybean", "ticker": "ZS=F"},
    {"category": "원자재", "folder": "[Commodity]Sugar", "name": "Sugar", "ticker": "SB=F"},
    {"category": "원자재", "folder": "[Commodity]Coffee", "name": "Coffee", "ticker": "KC=F"},

    # --- 채권 ---
    {"category": "채권", "folder": "[Bond]US 10Y Yield", "name": "US 10Y Treasury Yield", "ticker": "^TNX"},
    {"category": "채권", "folder": "[Bond]US 30Y Yield", "name": "US 30Y Treasury Yield", "ticker": "^TYX"},
    {"category": "채권", "folder": "[Bond]US 5Y Yield", "name": "US 5Y Treasury Yield", "ticker": "^FVX"},
    {"category": "채권", "folder": "[Bond]US 3M Yield", "name": "US 3M Treasury Yield", "ticker": "^IRX"},
    {"category": "채권", "folder": "[ETF]US Long Treasury", "name": "TLT", "ticker": "TLT"},
    {"category": "채권", "folder": "[ETF]US Mid Treasury", "name": "IEF", "ticker": "IEF"},
    {"category": "채권", "folder": "[ETF]US Short Treasury", "name": "SHY", "ticker": "SHY"},
    {"category": "채권", "folder": "[ETF]US Aggregate Bond", "name": "AGG", "ticker": "AGG"},
    {"category": "채권", "folder": "[ETF]US Corp Bond", "name": "LQD", "ticker": "LQD"},
    {"category": "채권", "folder": "[ETF]US High Yield", "name": "HYG", "ticker": "HYG"},

    # --- 1달러당 각국 화폐 (1 USD = X Local Currency) ---
    {"category": "환율", "folder": "[Currency]USD_KRW", "name": "USD to KRW", "ticker": "KRW=X"}, # 한국 원
    {"category": "환율", "folder": "[Currency]USD_JPY", "name": "USD to JPY", "ticker": "JPY=X"}, # 일본 엔
    {"category": "환율", "folder": "[Currency]USD_CNY", "name": "USD to CNY", "ticker": "CNY=X"}, # 중국 위안 (역내)
    {"category": "환율", "folder": "[Currency]USD_HKD", "name": "USD to HKD", "ticker": "HKD=X"}, # 홍콩 달러
    {"category": "환율", "folder": "[Currency]USD_TWD", "name": "USD to TWD", "ticker": "TWD=X"}, # 대만 달러
    {"category": "환율", "folder": "[Currency]USD_INR", "name": "USD to INR", "ticker": "INR=X"}, # 인도 루피
    {"category": "환율", "folder": "[Currency]USD_IDR", "name": "USD to IDR", "ticker": "IDR=X"}, # 인도네시아 루피아
    {"category": "환율", "folder": "[Currency]USD_THB", "name": "USD to THB", "ticker": "THB=X"}, # 태국 바트
    {"category": "환율", "folder": "[Currency]USD_PHP", "name": "USD to PHP", "ticker": "PHP=X"}, # 필리핀 페소
    {"category": "환율", "folder": "[Currency]USD_CAD", "name": "USD to CAD", "ticker": "CAD=X"}, # 캐나다 달러
    {"category": "환율", "folder": "[Currency]USD_BRL", "name": "USD to BRL", "ticker": "BRL=X"}, # 브라질 헤알
    {"category": "환율", "folder": "[Currency]USD_MXN", "name": "USD to MXN", "ticker": "MXN=X"}, # 멕시코 페소
    {"category": "환율", "folder": "[Currency]USD_CHF", "name": "USD to CHF", "ticker": "CHF=X"}, # 스위스 프랑
    {"category": "환율", "folder": "[Currency]USD_SEK", "name": "USD to SEK", "ticker": "SEK=X"}, # 스웨덴 크로나
    {"category": "환율", "folder": "[Currency]USD_DKK", "name": "USD to DKK", "ticker": "DKK=X"}, # 덴마크 크로네
    {"category": "환율", "folder": "[Currency]USD_HUF", "name": "USD to HUF", "ticker": "HUF=X"}, # 헝가리 포린트
    {"category": "환율", "folder": "[Currency]USD_ILS", "name": "USD to ILS", "ticker": "ILS=X"}, # 이스라엘 세켈
    {"category": "환율", "folder": "[Currency]USD_SAR", "name": "USD to SAR", "ticker": "SAR=X"}, # 사우디 리얄
    {"category": "환율", "folder": "[Currency]USD_TRY", "name": "USD to TRY", "ticker": "TRY=X"}, # 튀르키예 리라
    {"category": "환율", "folder": "[Currency]USD_PKR", "name": "USD to PKR", "ticker": "PKR=X"}, # 파키스탄 루피

    # --- 1 각국 화폐당 달러 (1 Local Currency = X USD) ---
    {"category": "환율", "folder": "[Currency]EUR_USD", "name": "EUR to USD", "ticker": "EURUSD=X"}, # 유로
    {"category": "환율", "folder": "[Currency]GBP_USD", "name": "GBP to USD", "ticker": "GBPUSD=X"}, # 영국 파운드
    {"category": "환율", "folder": "[Currency]AUD_USD", "name": "AUD to USD", "ticker": "AUDUSD=X"}, # 호주 달러
    {"category": "환율", "folder": "[Currency]NZD_USD", "name": "NZD to USD", "ticker": "NZDUSD=X"}, # 뉴질랜드 달러

    # --- 기타 주요 환율 지표 ---
    {"category": "환율", "folder": "[Currency]JPY_KRW", "name": "JPY to KRW", "ticker": "JPYKRW=X"}, # 엔/원 (100엔 기준이 아닌 1엔 기준임에 주의)
    {"category": "환율", "folder": "[Currency]Dollar Index", "name": "US Dollar Index", "ticker": "DX-Y.NYB"} # 달러 인덱스
]

def update_daily_data():
    base_dir = "stock" # 깃허브 최상위 폴더 기준
    
    for asset in assets:
        ticker = asset["ticker"]
        category = asset["category"]
        region = asset.get("region", "")
        folder = asset["folder"]
        base_name = asset["name"]
        
        # 1. 대상 폴더 경로 찾기
        if region:
            target_dir = os.path.join(base_dir, category, region, folder)
        else:
            target_dir = os.path.join(base_dir, category, folder)
            
        if not os.path.exists(target_dir):
            print(f"❌ 폴더 없음 (건너뜀): {target_dir}")
            continue

        # 2. 폴더 내에서 해당 종목의 CSV 파일 찾기 (연도 태그 무시하고 찾음)
        existing_file = None
        for file in os.listdir(target_dir):
            if file.startswith(base_name + "_") and file.endswith(".csv"):
                existing_file = os.path.join(target_dir, file)
                break
                
        if not existing_file:
            print(f"❌ 파일 없음 (건너뜀): {base_name} in {target_dir}")
            continue

        print(f"[{base_name}] 최신 데이터 업데이트 중... ({ticker})")

        try:
            # 3. 기존 데이터 불러오기
            df_existing = pd.read_csv(existing_file, index_col='Date')
            df_existing.index = pd.to_datetime(df_existing.index)
            last_date = df_existing.index.max()
            last_price = df_existing.loc[last_date, 'Price']

            # 4. 최근 5일치 데이터 받아오기 (휴일 등 누락 방지)
            df_recent = yf.download(ticker, period="5d", progress=False)
            
            if df_recent.empty:
                continue

            # 다중 인덱스 평탄화
            if isinstance(df_recent.columns, pd.MultiIndex):
                df_recent.columns = df_recent.columns.droplevel(1)

            # 가격 설정 및 장중 공란 제거
            if 'Adj Close' in df_recent.columns:
                df_recent['Price'] = df_recent['Adj Close']
            else:
                df_recent['Price'] = df_recent['Close']
                
            df_recent.dropna(subset=['Price'], inplace=True)
            df_recent.index = pd.to_datetime(df_recent.index.date) # 시간 제거
            
            # 5. 기존 데이터의 마지막 날짜보다 '이후'인 새로운 날짜만 추출
            new_rows = df_recent[df_recent.index > last_date].copy()
            
            if new_rows.empty:
                print(f"  -> 🔹 이미 최신 상태입니다. (마지막 반영: {last_date.strftime('%Y-%m-%d')})")
                continue
                
            # 6. 새로운 날짜의 Change % 계산 (수익률)
            new_rows.rename(columns={'Volume': 'Vol.'}, inplace=True)
            
            for idx, row in new_rows.iterrows():
                curr_price = row['Price']
                change_pct = ((curr_price - last_price) / last_price) * 100
                new_rows.loc[idx, 'Change %'] = f"{change_pct:.2f}%"
                last_price = curr_price # 여러 날짜가 추가될 경우를 대비해 갱신
                
            new_rows = new_rows[['Price', 'Open', 'High', 'Low', 'Vol.', 'Change %']]
            
            # 7. 기존 데이터와 합치고 다시 내림차순 정렬 (최신이 맨 위로)
            df_combined = pd.concat([new_rows, df_existing])
            df_combined.sort_index(ascending=False, inplace=True)
            
            # 날짜 포맷 원상 복구 및 저장
            df_combined.index = df_combined.index.strftime('%m/%d/%Y')
            df_combined.index.name = 'Date'
            df_combined.to_csv(existing_file)
            
            print(f"  -> ✅ 성공! {len(new_rows)}일치 데이터가 추가되었습니다.")

        except Exception as e:
            print(f"  -> ❌ 에러 발생 ({ticker}): {e}")

if __name__ == "__main__":
    print("🔄 일일 금융 데이터 업데이트를 시작합니다...\n" + "="*50)
    update_daily_data()
    print("="*50 + "\n🎉 모든 데이터 업데이트가 완료되었습니다!")
