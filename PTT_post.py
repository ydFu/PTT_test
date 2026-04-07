#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PyPtt import PTT

# --- 設定區 ---
PTT_ID = "你的帳號"
PTT_PW = "你的密碼"
BOARD = "Test"

def main():
    ptt_bot = PTT.API()
    
    try:
        print(f"🚀 正在連線 PTT (WebSocket)...")
        ptt_bot.login(PTT_ID, PTT_PW)
        print("✅ 登入成功")

        print(f"📝 正在前往 [{BOARD}] 發文...")
        
        # 關鍵修正：
        # 1. 將文章分類參數正名為 'title_index' (int型態)
        # 2. 明確寫出參數名稱 (board, title_index, title, content)
        ptt_bot.post(
            board=BOARD,
            title_index=1,
            title="Python PyPtt 2.0.8 終極測試",
            content="看到這篇代表我們終於把 2.0.8 的參數搞定了！\n(灑花)\n這比 telnetlib 好用太多了。"
        )
        
        print("🎉 發文成功！請上 PTT Test 板確認！")

    except PTT.Exceptions.NoSuchBoard:
        print(f"❌ 錯誤: 看板 {BOARD} 不存在")
    except Exception as e:
        print(f"⚠️ 錯誤詳情: {e}")
        
    finally:
        try:
            ptt_bot.logout()
            print("🚪 已登出")
        except:
            pass

if __name__ == "__main__":
    main()