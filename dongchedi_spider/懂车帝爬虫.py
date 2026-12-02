# -*- coding:utf-8 -*-

"""
懂车帝二手车爬虫
功能：
chapters. 获取二手车列表
2. 自动翻页
3. 保存CSV
"""

import requests
import csv
import time
import random
import json


# =========================
# 配置区域
# =========================


CITY = "北京"

MAX_PAGE = 50


# 浏览器Cookie
# F12 -> Network -> 请求 -> Request Headers复制
COOKIE = ""


OUTPUT = "car_data.csv"



# =========================
# 创建文件
# =========================


file = open(
    OUTPUT,
    "w",
    encoding="utf-8-sig",
    newline=""
)


writer = csv.DictWriter(
    file,
    fieldnames=[
        "标题",
        "品牌",
        "车型",
        "款式",
        "年份",
        "价格",
        "公里数",
        "城市",
        "车辆ID"
    ]
)


writer.writeheader()



# =========================
# Session
# =========================


session = requests.Session()


headers = {

    "User-Agent":
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 "
    "Chrome/120 Safari/537.36",


    "Accept":
    "application/json,text/plain,*/*",


    "Referer":
    "https://www.dongchedi.com/usedcar",


    "Cookie":
    COOKIE

}



# =========================
# 获取数据
# =========================


def get_page(page):


    url = (
        "https://www.dongchedi.com/"
        "motor/pc/sh/sh_sku_list"
    )


    params = {

        "aid":1839,

        "app_name":
        "auto_web_pc"

    }


    data = {


        "sh_city_name":
        CITY,


        "page":
        page,


        "limit":
        60

    }



    for retry in range(5):

        try:


            print(
                f"正在获取第{page}页..."
            )


            r=session.post(

                url,

                params=params,

                data=data,

                headers=headers,

                timeout=20

            )


            print(
                "状态:",
                r.status_code
            )


            if r.status_code != 200:

                time.sleep(3)

                continue



            result=r.json()


            return result



        except Exception as e:


            print(
                "错误:",
                e
            )


            time.sleep(5)



    return None





# =========================
# 数据解析
# =========================


def parse(json_data):


    cars=[]


    if not json_data:

        return cars



    try:


        data=json_data.get(
            "data",
            {}
        )


        cars=data.get(
            "search_sh_sku_info_list",
            []
        )


    except:


        pass



    return cars





# =========================
# 保存
# =========================


def save(cars):


    count=0


    for car in cars:


        try:


            row={


            "标题":
            car.get(
                "title",
                ""
            ),


            "品牌":
            car.get(
                "brand_name",
                ""
            ),


            "车型":
            car.get(
                "series_name",
                ""
            ),



            "款式":
            car.get(
                "car_name",
                ""
            ),



            "年份":
            car.get(
                "car_year",
                ""
            ),



            "价格":
            car.get(
                "sh_price",
                ""
            ),



            "公里数":
            car.get(
                "sub_title",
                ""
            ),



            "城市":
            car.get(
                "brand_source_city_name",
                ""
            ),



            "车辆ID":
            car.get(
                "car_id",
                ""
            )


            }


            writer.writerow(row)


            count+=1



        except Exception as e:


            print(
                "保存错误:",
                e
            )



    file.flush()


    return count





# =========================
# 主程序
# =========================


def main():


    total=0


    for page in range(1,MAX_PAGE+1):


        data=get_page(page)


        cars=parse(data)



        if not cars:


            print(
                "没有数据，结束"
            )

            break



        n=save(cars)


        total+=n



        print(
            f"第{page}页保存{n}条"
        )


        time.sleep(
            random.uniform(3,6)
        )



    print(
        "完成，总数量:",
        total
    )





if __name__=="__main__":


    try:


        main()


    finally:


        file.close()