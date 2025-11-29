from time import sleep
import webbrowser
import requests
import re
import time
import os
import urllib.request
#来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB
#来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB
#来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB
#来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB
# Config
SIZE_MAP = {
    0: "original", 1: "regular",
    2: "small", 3: "thumb", 4: "mini"
}
AI_MAP = {0: "false", 1: "true"}


def printSep():
    print("------------------------------------------------------")


def backToMenu():
    print("\n")
    printSep()
    showMenu()


def welcomeMsg():
    print("欢迎使用AIH涩图生成器！")
    sleep(1)
    print("by：@泉神 TG：@GOD_SONNB 感谢来自「Lolicon APP」的API提供！")


def showHelp():
    print("\n使用说明")
    print("参数:")
    print("R18(0.否 1.是 2.混合)")
    print("Tag(输入你想看的标签 使用'|'表示或)")
    print("Size(0.原图 1.大 2.小 3.特小 4.迷你)")
    print("Ai(0.否 1.是)")
    backToMenu()

#来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB
#来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB
def openDocs():
    webbrowser.open("https://docs.api.lolicon.app/#/setu")
    print("已打开API文档")


def showMenu():
    cmd = input("请选择: 1.单张生成  2.批量生成  3.使用说明  4.API接口 \n")

    actions = {
        "1": genSingleImage,
        "2": genBatchImages,
        "3": showHelp,
        "4": openDocs
    }

    if cmd in actions:
        actions[cmd]()
    else:
        print("输入错误")
        showMenu()


def getUserInput():
    print("\n>>图片生成设置")

    r18 = input("R18(0/1/2):")
    if r18 not in ["0", "1", "2"]:
        print("输入错误，使用默认值")
        r18 = "0"

    tag = input("标签（可空）:")

    try:
        sizeNum = int(input("尺寸(0-4):"))
        size = SIZE_MAP.get(sizeNum, "original")
    except:
        print("输入错误，使用默认尺寸")
        size = "original"

    try:
        aiNum = int(input("AI(0/1):"))
        ai = AI_MAP.get(aiNum, "false")
    except:
        print("输入错误，使用默认值")
        ai = "false"

    return r18, tag, size, ai
#来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB
#来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB

def getBatchCount():
    try:
        count = int(input("生成数量: "))
        if count <= 0:
            print("数量必须大于0，使用默认值1")
            return 1
        return min(count, 50)  # 限制最大50张
    except:
        print("输入错误，使用默认值1")
        return 1


def getImgUrl(text):
    pattern = r'https://[^\s]+?\.(?:jpg|png)'
    urls = re.findall(pattern, text, re.IGNORECASE)
    return urls[0] if urls else None


def downloadImage(imgUrl, saveDir, filename):

    try:
        imgPath = os.path.join(saveDir, filename)
        urllib.request.urlretrieve(imgUrl, imgPath)
        return imgPath
    except Exception as e:
        print(f"下载失败: {e}")
        return None


def genSingleImage():
    r18, tag, size, ai = getUserInput()
    generateImages(r18, tag, size, ai, 1)


def genBatchImages():
    r18, tag, size, ai = getUserInput()
    count = getBatchCount()
    generateImages(r18, tag, size, ai, count)


def generateImages(r18, tag, size, ai, count):

    url = f"https://api.lolicon.app/setu/v2?r18={r18}&tag={tag}&size={size}&ai={ai}"
    print(f"请求URL: {url}")
    print(f"生成数量: {count}张")
    # 来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB
    # 来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB
    # 保存目录
    curDir = os.path.dirname(os.path.abspath(__file__))
    imgDir = os.path.join(curDir, "image")
    os.makedirs(imgDir, exist_ok=True)

    success_count = 0

    for i in range(count):
        print(f"\n正在生成第 {i + 1}/{count} 张...")

        try:
            r = requests.get(url)
            r.raise_for_status()

            imgUrl = getImgUrl(r.text)
            if not imgUrl:
                print(f"第 {i + 1} 张: 未找到图片链接")
                continue

            print(f"第 {i + 1} 张: 找到图片链接并开始下载")

            # 下载图片
            timestamp = int(time.time())
            filename = f"img_{timestamp}_{i + 1}.jpg"
            imgPath = downloadImage(imgUrl, imgDir, filename)

            if imgPath:
                print(f"第 {i + 1} 张: 保存成功 - {imgPath}")
                success_count += 1
            else:
                print(f"第 {i + 1} 张: 保存失败")
            # 来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB
            # 来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB

            if i < count - 1:
                sleep(1)

        except Exception as e:
            print(f"第 {i + 1} 张: 出错 - {e}")

    print(f"\n生成完成！成功: {success_count}/{count} 张")
    backToMenu()
#来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB
#来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB来自@GOD_SONNB

if __name__ == '__main__':
    welcomeMsg()
    showMenu()