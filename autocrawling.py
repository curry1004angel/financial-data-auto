import os
import pandas as pd
import yfinance as yf
from datetime import datetime

assets = [
    # ===========================================
    # 📈 1. 주식 (지수 - Index: 배당 없음, 시장 지표용)
    # ==========================================
    # ==========================================
    # 📈 1-1. 주식 (북미 & 남미)
    # ==========================================
    {"category": "주식", "region": "북미 & 남미", "folder": "[US]S&P 500", "name": "S&P 500", "ticker": "^GSPC"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[US]S&P 500 TR", "name": "S&P 500 TR", "ticker": "^SP500TR"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[US]Dow Jones", "name": "Dow Jones", "ticker": "^DJI"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[US]NASDAQ", "name": "NASDAQ", "ticker": "^IXIC"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[US]Russell 2000", "name": "Russell 2000", "ticker": "^RUT"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[US]VIX", "name": "VIX", "ticker": "^VIX"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[Canada]S&P TSX", "name": "S&P TSX", "ticker": "^GSPTSE"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[Brazil]Bovespa", "name": "Bovespa", "ticker": "^BVSP"},
    {"category": "주식", "region": "북미 & 남미", "folder": "[Mexico]IPC", "name": "Mexico IPC", "ticker": "^MXX"},

    # ==========================================
    # 📈 1-2. 주식 (아시아 & 태평양)
    # ==========================================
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

    # ==========================================
    # 📈 1-3. 주식 (유럽)
    # ==========================================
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

    # ==========================================
    # 📈 1-4. 주식 (중동, 아프리카 & 기타)
    # ==========================================
    {"category": "주식", "region": "중동, 아프리카 & 기타", "folder": "[Israel]TA 35", "name": "Israel TA 35", "ticker": "TA35.TA"},
    {"category": "주식", "region": "중동, 아프리카 & 기타", "folder": "[Saudi Arabia]Tadawul", "name": "Saudi Tadawul", "ticker": "^TASI.SR"},
    {"category": "주식", "region": "중동, 아프리카 & 기타", "folder": "[Turkiye]BIST 100", "name": "Turkiye BIST 100", "ticker": "XU100.IS"},
    {"category": "주식", "region": "중동, 아프리카 & 기타", "folder": "[Pakistan]KSE100", "name": "Pakistan KSE100", "ticker": "^KSE"},

    # ==========================================
    # 📈 1-5. 주식 (글로벌 종합)
    # ==========================================
    {"category": "주식", "region": "글로벌 종합", "folder": "[World]MSCI World", "name": "MSCI World", "ticker": "URTH"},
    {"category": "주식", "region": "글로벌 종합", "folder": "[World]MSCI Emerging Markets", "name": "Emerging Markets", "ticker": "EEM"},


    # ==========================================
    # 🛢️ 2. 원자재 (선물 - Futures: 배당 없음, 시장 지표용)
    # ==========================================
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

    # ==========================================
    # 🏦 3. 채권 (금리 - Yields: 이자 없음, 시장 지표용)
    # ==========================================
    {"category": "채권", "folder": "[Bond]US 10Y Yield", "name": "US 10Y Treasury Yield", "ticker": "^TNX"},
    {"category": "채권", "folder": "[Bond]US 30Y Yield", "name": "US 30Y Treasury Yield", "ticker": "^TYX"},
    {"category": "채권", "folder": "[Bond]US 5Y Yield", "name": "US 5Y Treasury Yield", "ticker": "^FVX"},
    {"category": "채권", "folder": "[Bond]US 3M Yield", "name": "US 3M Treasury Yield", "ticker": "^IRX"},

    # ==========================================
    # 💵 4. 환율 (Currencies)
    # ==========================================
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
    {"category": "환율", "folder": "[Currency]Dollar Index", "name": "US Dollar Index", "ticker": "DX-Y.NYB"}, # 달러 인덱스

    # ==========================================
    # ⭐ 5. ETF (실전 백테스팅용: 배당금 포함, 달러 기준 거래)
    # ==========================================
    # --- ETF > 주식 ---
    {"category": "ETF", "asset_type": "주식", "region": "북미 & 남미", "folder": "[US]S&P 500", "name": "SPY", "ticker": "SPY"}, # S&P 500 대장 ETF
    {"category": "ETF", "asset_type": "주식", "region": "북미 & 남미", "folder": "[US]NASDAQ", "name": "QQQ", "ticker": "QQQ"}, # 나스닥 대장 ETF
    {"category": "ETF", "asset_type": "주식", "region": "북미 & 남미", "folder": "[US]Dow Jones", "name": "DIA", "ticker": "DIA"}, # 다우존스 ETF
    {"category": "ETF", "asset_type": "주식", "region": "북미 & 남미", "folder": "[US]Russell 2000", "name": "IWM", "ticker": "IWM"}, # 러셀 2000 ETF
    {"category": "ETF", "asset_type": "주식", "region": "아시아 & 태평양", "folder": "[Korea]KOSPI", "name": "EWY", "ticker": "EWY"}, # 한국 투자 ETF
    {"category": "ETF", "asset_type": "주식", "region": "아시아 & 태평양", "folder": "[Japan]Nikkei", "name": "EWJ", "ticker": "EWJ"}, # 일본 투자 ETF
    {"category": "ETF", "asset_type": "주식", "region": "아시아 & 태평양", "folder": "[China]Broad", "name": "MCHI", "ticker": "MCHI"}, # 중국 투자 ETF
    {"category": "ETF", "asset_type": "주식", "region": "아시아 & 태평양", "folder": "[India]Nifty", "name": "INDA", "ticker": "INDA"}, # 인도 투자 ETF
    {"category": "ETF", "asset_type": "주식", "region": "유럽", "folder": "[Europe]Broad", "name": "VGK", "ticker": "VGK"}, # 유럽 전체 투자 ETF
    {"category": "ETF", "asset_type": "주식", "region": "글로벌 종합", "folder": "[World]MSCI World", "name": "URTH", "ticker": "URTH"}, # 전 세계 선진국 ETF
    {"category": "ETF", "asset_type": "주식", "region": "글로벌 종합", "folder": "[World]Emerging", "name": "EEM", "ticker": "EEM"}, # 신흥국 전체 ETF

    # --- ETF > 채권 (기존 채권 폴더에서 이사 옴!) ---
    {"category": "ETF", "asset_type": "채권", "folder": "[ETF]US Long Treasury", "name": "TLT", "ticker": "TLT"}, # 20년 이상 국채
    {"category": "ETF", "asset_type": "채권", "folder": "[ETF]US Mid Treasury", "name": "IEF", "ticker": "IEF"}, # 7~10년 국채
    {"category": "ETF", "asset_type": "채권", "folder": "[ETF]US Short Treasury", "name": "SHY", "ticker": "SHY"}, # 1~3년 국채
    {"category": "ETF", "asset_type": "채권", "folder": "[ETF]US Aggregate Bond", "name": "AGG", "ticker": "AGG"}, # 종합 채권
    {"category": "ETF", "asset_type": "채권", "folder": "[ETF]US Corp Bond", "name": "LQD", "ticker": "LQD"}, # 회사채
    {"category": "ETF", "asset_type": "채권", "folder": "[ETF]US High Yield", "name": "HYG", "ticker": "HYG"}, # 하이일드 채권

    # --- ETF > 원자재 (선물 대신 투자할 수 있는 상품들) ---
    {"category": "ETF", "asset_type": "원자재", "folder": "[Commodity]Gold", "name": "GLD", "ticker": "GLD"}, # 금 ETF
    {"category": "ETF", "asset_type": "원자재", "folder": "[Commodity]Silver", "name": "SLV", "ticker": "SLV"}, # 은 ETF
    {"category": "ETF", "asset_type": "원자재", "folder": "[Commodity]WTI Crude Oil", "name": "USO", "ticker": "USO"}, # 원유 ETF
    {"category": "ETF", "asset_type": "원자재", "folder": "[Commodity]Broad Agriculture", "name": "DBA", "ticker": "DBA"}, # 농산물 종합 ETF (옥수수, 밀 등)
    {"category": "ETF", "asset_type": "원자재", "folder": "[Commodity]Copper", "name": "CPER", "ticker": "CPER"} # 구리 ETF
]

def update_daily_data():
    # 💡 깃허브 서버에서는 최상위 폴더 이름인 "stock"을 기준으로 시작합니다.
    base_dir = "stock" 
    
    for asset in assets:
        ticker = asset["ticker"]
        category_name = asset["category"]
        folder_name = asset["folder"]
        base_name = asset["name"]
        
        # 💡 핵심 1: 업그레이드된 스마트 경로 탐색기 (ETF 하위 폴더까지 완벽 추적)
        path_parts = [base_dir, category_name]
        if "asset_type" in asset:
            path_parts.append(asset["asset_type"]) # 예: 주식, 채권, 원자재
        if "region" in asset:
            path_parts.append(asset["region"])     # 예: 북미 & 남미
        path_parts.append(folder_name)             # 예: [US]S&P 500
        
        # 리스트에 있는 항목들을 슬래시(/)로 합쳐서 최종 경로 완성
        target_dir = os.path.join(*path_parts)
            
        if not os.path.exists(target_dir):
            print(f"❌ 폴더 없음 (건너뜀): {target_dir}")
            continue

        # 해당 폴더 안에서 연도(_1927 등)가 붙은 CSV 파일 찾기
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
            # 기존 데이터 불러오기
            df_existing = pd.read_csv(existing_file, index_col='Date')
            df_existing.index = pd.to_datetime(df_existing.index)
            last_date = df_existing.index.max()
            last_price = df_existing.loc[last_date, 'Price']

            # 💡 핵심 2: actions=True 를 넣어서 새로운 날짜의 배당금도 가져옵니다!
            df_recent = yf.download(ticker, period="5d", progress=False, actions=True)
            
            if df_recent.empty:
                continue

            if isinstance(df_recent.columns, pd.MultiIndex):
                df_recent.columns = df_recent.columns.droplevel(1)

            if 'Adj Close' in df_recent.columns:
                df_recent['Price'] = df_recent['Adj Close']
            else:
                df_recent['Price'] = df_recent['Close']
                
            df_recent.dropna(subset=['Price'], inplace=True)
            df_recent.index = pd.to_datetime(df_recent.index.date)
            
            new_rows = df_recent[df_recent.index > last_date].copy()
            
            if new_rows.empty:
                print(f"  -> 🔹 이미 최신 상태입니다. (마지막 반영: {last_date.strftime('%Y-%m-%d')})")
                continue
                
            new_rows.rename(columns={'Volume': 'Vol.'}, inplace=True)
            
            for idx, row in new_rows.iterrows():
                curr_price = row['Price']
                change_pct = ((curr_price - last_price) / last_price) * 100
                new_rows.loc[idx, 'Change %'] = f"{change_pct:.2f}%"
                last_price = curr_price 
                
            # 💡 배당금이 없는 지수나 환율일 경우 0.0으로 채워주기
            if 'Dividends' not in new_rows.columns:
                new_rows['Dividends'] = 0.0
                
            # 💡 기존 엑셀과 동일하게 'Dividends' 열을 포함하여 합칠 준비 완료
            new_rows = new_rows[['Price', 'Open', 'High', 'Low', 'Vol.', 'Change %', 'Dividends']]
            
            df_combined = pd.concat([new_rows, df_existing])
            df_combined.sort_index(ascending=False, inplace=True)
            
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
