
import cv2
import math
import os
import numpy as np


# ==========================================
# HAM 1: DOC ANH
# ==========================================

def doc_anh():

    duong_dan = os.path.join(
        os.path.dirname(__file__), "anhTest1.jpg"
    )

    img = cv2.imread(duong_dan)

    if img is None:
        print("Khong doc duoc anh")
        return None, 1.0

    MAX_W, MAX_H = 1200, 800

    h, w = img.shape[:2]

    scale = min(MAX_W / w, MAX_H / h, 1.0)

    if scale < 1:
        img = cv2.resize(
            img, None, fx=scale, fy=scale
        )

    return img, scale


# ==========================================
# HAM CHON DIEM TREN ANH
# ==========================================

def chon_diem(img, so_diem, ten_cua_so):

    points = []
    display = img.copy()

    def click(event, x, y, flags, param):

        if event == cv2.EVENT_LBUTTONDOWN:

            if len(points) < so_diem:

                points.append((x, y))

                cv2.circle(
                    display, (x, y), 5,
                    (0, 255, 0), -1
                )

                cv2.putText(
                    display,
                    f"P{len(points)}",
                    (x + 10, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (0, 0, 255), 2
                )

                print(
                    f"Diem P{len(points)}: ({x}, {y})"
                )

    cv2.namedWindow(ten_cua_so)
    cv2.setMouseCallback(ten_cua_so, click)

    while True:

        cv2.imshow(ten_cua_so, display)

        key = cv2.waitKey(1) & 0xFF

        if len(points) == so_diem:
            cv2.waitKey(500)
            break

        if key == ord('q'):
            points.clear()
            break

    cv2.destroyWindow(ten_cua_so)

    return points


# ==========================================
# HAM 2: CHON 4 DIEM TREN ANH
# ==========================================

def chon_4_diem(img):

    print("\nCHON 4 GOC CUA MAT PHANG")
    print("Thu tu: tren trai, tren phai,")
    print("        duoi phai, duoi trai")

    points = chon_diem(
        img, 4, "Chon 4 diem hieu chuan"
    )

    return points


# ==========================================
# HAM 3: NHAP TOA DO WORLD PLANE
# ==========================================

def nhap_toa_do_world():

    print("\nNHAP KICH THUOC MAT PHANG")

    rong = float(input("Chieu rong (cm): "))
    cao = float(input("Chieu cao (cm): "))

    world_points = np.float32([
        [0, 0],
        [rong, 0],
        [rong, cao],
        [0, cao]
    ])

    return world_points


# ==========================================
# HAM 4: TINH HOMOGRAPHY
# ==========================================

def tinh_homography(image_points, world_points):

    image_points = np.float32(image_points)

    H, mask = cv2.findHomography(
        image_points,
        world_points,
        method=0
    )

    if H is None:
        print("Khong tinh duoc ma tran H")
        return None

    print("\nMa tran Homography H:")
    print(H)

    return H


# ==========================================
# HAM 5: CHON 2 DIEM CAN DO
# ==========================================

def chon_2_diem(img):

    print("\nCHON 2 DIEM CAN DO")
    print("Click diem thu nhat va diem thu hai")

    points = chon_diem(
        img, 2, "Do khoang cach"
    )

    if len(points) != 2:
        return None

    return points


# ==========================================
# HAM 6: BACK-PROJECT IMAGE TO WORLD
# ==========================================

def back_project(image_points, H):

    H_inv = np.linalg.inv(H)

    world_result = []

    for point in image_points:

        p = np.array([
            point[0],
            point[1],
            1.0
        ], dtype=np.float64)

        X = H_inv @ p

        X = X / X[2]

        world_result.append(
            (X[0], X[1])
        )

    print("\nTOA DO TRONG WORLD PLANE:")

    for i, point in enumerate(world_result):

        print(
            f"X{i+1} = ({point[0]:.3f}, "
            f"{point[1]:.3f}) cm"
        )

    return world_result


# ==========================================
# HAM 7: TINH KHOANG CACH EUCLIDEAN
# ==========================================

def tinh_khoang_cach(world_points):

    X1, Y1 = world_points[0]
    X2, Y2 = world_points[1]

    dx = X2 - X1
    dy = Y2 - Y1

    d = math.sqrt(dx**2 + dy**2)

    print("\nKET QUA DO KHOANG CACH:")

    print("dx =", round(dx, 3), "cm")
    print("dy =", round(dy, 3), "cm")

    print("Khoang cach =", round(d, 3), "cm")

    return d


# ==========================================
# HAM 8: HIEN THI KET QUA
# ==========================================

def hien_thi_ket_qua(img, points, d):

    display = img.copy()

    p1, p2 = points

    cv2.circle(
        display, p1, 6, (0, 255, 0), -1
    )

    cv2.circle(
        display, p2, 6, (0, 255, 0), -1
    )

    cv2.line(
        display, p1, p2, (255, 0, 0), 2
    )

    giua = (
        (p1[0] + p2[0]) // 2,
        (p1[1] + p2[1]) // 2
    )

    cv2.putText(
        display,
        f"d = {d:.3f} cm",
        giua,
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 0, 255),
        2
    )

    cv2.imshow("Ket qua do", display)

    print("\nNhan Q de thoat")

    while True:

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break

    cv2.destroyAllWindows()


# ==========================================
# CHUONG TRINH CHINH
# ==========================================

def main():

    # Buoc 1: Doc anh
    img, scale = doc_anh()

    if img is None:
        return

    # Buoc 2: Chon 4 diem tren anh
    image_points = chon_4_diem(img)

    if len(image_points) != 4:
        print("Chua chon du 4 diem")
        return

    # Buoc 3: Nhap toa do World Plane
    world_points = nhap_toa_do_world()

    # Buoc 4: Tinh Homography
    H = tinh_homography(
        image_points, world_points
    )

    if H is None:
        return

    # Buoc 5: Chon 2 diem can do
    measurement_points = chon_2_diem(img)

    if measurement_points is None:
        return

    # Buoc 6: Chieu nguoc ve World Plane
    world_result = back_project(
        measurement_points, H
    )

    # Buoc 7: Tinh khoang cach
    d = tinh_khoang_cach(world_result)

    # Buoc 8: Hien thi ket qua
    hien_thi_ket_qua(
        img, measurement_points, d
    )


if __name__ == "__main__":
    main()
