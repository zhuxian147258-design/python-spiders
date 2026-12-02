from datetime import time

from lxml import etree
import csv
import requests
# import os


"""
if not os.path.exists("douban_img"):
    os.mkdir("douban_img")
"""

headers = {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0"
}
#保存为csv文件
with open("douban_250.csv","w",encoding="utf-8",newline="") as file:
    #创建写入对象
    writer = csv.writer(file)
    #写入表头
    writer.writerow(["电影名称","电影封面"])

    #遍历页面
    for start in range(0,25,25):
        #构造url地址
        url = f"https://movie.douban.com/top250?start={start}"
        # print(url)
        try:
        # 发送请求：
            response = requests.get(url=url, headers=headers, timeout=10)
        #print(response.text)
            response.raise_for_status()
        except Exception as e:
            print(f"请求失败：{url}---->{e}")
            continue

        #解析html
        html = etree.HTML(response.text)
        #获取所有电影的目标信息（抓取猎物）
        #"电影名称","电影封面"
        items = html.xpath("//div[@class='item']")
        # print(items)
        #遍历
        for item in items:
            # print(item)
            try:
                title = item.xpath(".//div[@class='hd']/a/span[chapters]/text()")
                # print(title)
                photo = item.xpath(".//div[@class='pic']/a/img/@src")
                # print(title,photo)
                writer.writerow([title,photo])
            except Exception as e:
                print(f"请求失败：{url}---->{e}")
                continue

            """
            img_list = item.xpath('.//div[@class="pic"]/a/img/@src')
            img_url = img_list[0] if img_list else ""
            if img_url:
                resp_img = requests.get(img_url, headers=headers)
                # 保存图片，名称用电影名
                with open(f"douban_img/{title}.webp", "wb") as f:
                    f.write(resp_img.content)
                print(f"已保存：{title}")
"""
        print(f"已抓取：第{start // 25 + 1}页数据")
print("抓取完成")