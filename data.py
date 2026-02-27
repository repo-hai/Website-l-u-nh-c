import webbrowser
import csv
import os
import shutil
from wsgiref.validate import validator


# TẠO CÁC CLASS CỦA CHƯƠNG TRÌNH
class Video:
    def __init__(self, chude, link):
        self.chude = chude
        self.link = link

    def open(self):
        webbrowser.open(self.link)


class Playlist:
    def __init__(self, ID, tacgia, mota, danhgia, list_videos, status):
        self.ID = ID
        self.tacgia = tacgia
        self.mota = mota
        self.danhgia = danhgia
        self.list_videos = list_videos
        self.status = status
        


class User:
    def __init__(self, ID, username, password, email, sdt, check):
        self.ID = ID
        self.username = username
        self.password = password
        self.email = email
        self.sdt = sdt
        self.check = check


class Admin:
    def __init__(self, ID, username, password, email, sdt):
        self.ID = ID
        self.username = username
        self.password = password
        self.email = email
        self.sdt = sdt


# Luu User vao file

def Save_User(user):
    # Ghi thông tin người dùng vào file user.txt
    with open("user.txt", "a", encoding="utf-8") as file:
        if file.tell() != 0:
            file.write("\n")  # Thêm dòng mới nếu tệp không trống
        file.write(str(user.ID) + "</>")
        file.write(user.username + "</>")
        file.write(user.password + "</>")
        file.write(user.email + "</>")
        file.write(user.sdt + "</>")
        file.write(user.check)

    # Đường dẫn đến file gốc
    input_file_path = 'user.txt'
    # Đường dẫn đến file CSV đầu ra
    output_file_path = 'users.csv'

    # Đọc dữ liệu từ file user.txt và ghi vào file CSV
    with open(input_file_path, 'r', encoding="utf-8") as infile:
        with open(output_file_path, 'w', newline='', encoding="utf-8") as outfile:
            writer = csv.writer(outfile)

            for line in infile:
                row = line.strip().replace('</>', ',').split(',')
                writer.writerow(row)

    print(f"Dữ liệu đã được chuyển đổi và lưu vào {output_file_path}.")

    # Đường dẫn đến file CSV trong thư mục MySQL data
    mysql_data_path = r'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/users.csv'

    # Kiểm tra nếu file đã tồn tại và xóa nó
    if os.path.exists(mysql_data_path):
        os.remove(mysql_data_path)

    # Di chuyển file CSV
    shutil.move(output_file_path, mysql_data_path)
    print(f"File {output_file_path} đã được di chuyển vào {mysql_data_path}.")


# # Luu Admin vao file
def Save_Admin(admin):
    with open("admin.txt", "a", encoding="utf-8") as file:
        if file.tell() != 0:
            file.write("\n")  # Thêm dòng mới nếu tệp không trống
        file.write(str(admin.ID) + "</>")
        file.write(admin.username + "</>")
        file.write(admin.password + "</>")
        file.write(admin.email + "</>")
        file.write(admin.sdt)


# NHẬP PLAYLIST TỪ BÀN PHÍM
def read_video_from_keyboard():
    chude = input(" Nhập chủ đề video: ")
    link = input(" Nhập link video: ")
    video = Video(chude, link)
    return video


def read_videos_from_keyboard():
    list_videos = []
    n = input("Nhập số video: ")
    for i in range(int(n)):
        video = read_video_from_keyboard()
        list_videos.append(video)
    return list_videos


def read_playlist_from_keyboard(user):
    ID = user.ID
    tacgia = input("Tác giả: ")
    mota = input("Mô tả: ")
    danhgia = input("Đánh giá: ")
    list_videos = read_videos_from_keyboard()
    playlist = Playlist(ID, tacgia, mota, danhgia, list_videos)
    return playlist


# LƯU PLAYLIST VÀO FILE
def write_videos_to_text(list_videos, file):
    for i in range(len(list_videos)):
        file.write(list_videos[i].chude + "</>")
        file.write(list_videos[i].link + "</>")


def write_playlist_to_text(playlist, user, check):
    if check:
        # Đọc toàn bộ nội dung file để chỉnh sửa playlist
        with open("../Project_Python/data.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()

        # Ghi đè file với các thay đổi mới
        with open("../Project_Python/data.txt", "w", encoding="utf-8") as file:
            if file.tell() != 0:
                file.write("\n")  # Thêm dòng mới nếu tệp không trống
            found = False
            for line in lines:
                if line.startswith(user.ID + "</>"):
                    # Ghi lại playlist cập nhật cho user này
                    file.write(user.ID + "</>")
                    file.write(playlist.tacgia + "</>")
                    file.write(playlist.mota + "</>")
                    file.write(playlist.danhgia + "</>")
                    file.write(str(len(playlist.list_videos)) + "</>")
                    write_videos_to_text(playlist.list_videos, file)
                    file.write("\n")
                    found = True
                else:
                    file.write(line)  # Giữ nguyên các playlist khác
            if found:
                print("Đã cập nhật thông tin playlist thành công!")
    else:
        # Ghi thêm playlist mới
        with open("../Project_Python/data.txt", "a", encoding="utf-8") as file:
            # if file.tell() != 0:
            #     file.write("\n")  # Thêm dòng mới nếu tệp không trống
            file.write(user.ID + "</>")
            file.write(playlist.tacgia + "</>")
            file.write(playlist.mota + "</>")
            file.write(playlist.danhgia + "</>")
            file.write(str(len(playlist.list_videos)) + "</>")
            write_videos_to_text(playlist.list_videos, file)
            file.write("\n")
        print("Đã tạo playlist mới thành công!")


# XÓA DỮ LIỆU TRONG FILE
def delete_playlist_from_text(playlist):
    with open("../Project_Python/data.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()
    with open("../Project_Python/data.txt", "w", encoding="utf-8") as file:
        for line in lines:
            skip = False
            if line.startswith(playlist.ID + "</>"):
                skip = True
            if not skip:
                file.write(line)


# Ban/Unban a user
def ban_user(user):
    with open("user.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()
    with open("user.txt", "w", encoding="utf-8") as file:
        for line in lines:
            # Kiểm tra nếu dòng bắt đầu với ID của người dùng cần cấm
            if line.startswith(user.ID + "</>") and user.check == "VALID":
                # Thay thế "VALID" thành "INVALID" trong dòng đó
                line = line.replace("VALID", "INVALID")
            file.write(line)  # Ghi các dòng vào file, bao gồm dòng đã cập nhật nếu cần
    print("Đã cấm người dùng thành công!")


def unban_user(user):
    with open("user.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()
    with open("user.txt", "w", encoding="utf-8") as file:
        for line in lines:
            # Kiểm tra nếu dòng bắt đầu với ID của người dùng cần bỏ cấm
            if line.startswith(user.ID + "</>") and user.check == "INVALID":
                # Thay thế "INVALID" thành "VALID" trong dòng đó
                line = line.replace("INVALID", "VALID")
            file.write(line)  # Ghi các dòng vào file, bao gồm dòng đã cập nhật nếu cần
    print("Đã bỏ cấm người dùng thành công!")


# IN PLAYLIST RA MÀN HÌNH
def print_video(video):
    print("    Chủ đề: " + video.chude)
    print("    Link: " + video.link)


def print_videos(list_videos):
    print("Danh sách video:")
    for i in range(len(list_videos)):
        print("- Video " + str(i + 1) + " :")
        print_video(list_videos[i])


def print_playlist_to_monitor(playlist):
    print("------------")
    print("ID: " + playlist.ID)
    print("Tác giả: " + playlist.tacgia)
    print("Mô tả: " + playlist.mota)
    print("Đánh giá: " + playlist.danhgia)
    print_videos(playlist.list_videos)
    print("------------")


def print_user_to_monitor(user):
    print("------------")
    print("ID: " + user.ID)
    print("Name: " + user.username)
    print("Email: " + user.email)
    print("Sdt: " + user.sdt)
    print("Check: " + user.check)
    print("------------")


# ĐỌC DỮ LIỆU TỪ FILE
def read_videos_from_text(file, data):
    list_videos = []
    slg = data[4]
    slg = int(slg)
    k = 5
    for i in range(slg):
        chude = data[k]
        link = data[k + 1]
        k += 2
        video = Video(chude, link)
        list_videos.append(video)
    return list_videos


def read_playlist_from_text():
    list_playlist = []
    with open("../Project_Python/data.txt", "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()  # Loại bỏ ký tự xuống dòng
            if line:  # Kiểm tra xem dòng có dữ liệu không
                data = line.split("</>")
                ID = data[0]
                tacgia = data[1]
                mota = data[2]
                danhgia = data[3]
                list_videos = read_videos_from_text(file, data)
                playlist = Playlist(ID, tacgia, mota, danhgia, list_videos)
                list_playlist.append(playlist)
    return list_playlist


def read_list_user_from_text():
    list_user = []
    with open("../Project_Python/user.txt", "r") as file:
        for line in file:
            line = line.strip()  # Loại bỏ ký tự xuống dòng
            if line:  # Kiểm tra xem dòng có dữ liệu không
                data = line.split("</>")
                ID = data[0]
                username = data[1]
                password = data[2]
                email = data[3]
                sdt = data[4]
                check = data[5].replace("<NewUser>", "")
                user = User(ID, username, password, email, sdt, check)
                list_user.append(user)
    return list_user


def read_list_admin_from_text():
    list_admin = []
    with open("../Project_Python/admin.txt", "r") as file:
        for line in file:
            line = line.strip()  # Loại bỏ ký tự xuống dòng
            if line:  # Kiểm tra xem dòng có dữ liệu không
                data = line.split("</>")
                ID = data[0]
                username = data[1]
                password = data[2]
                email = data[3]
                sdt = data[4].replace("<NewAdmin>", "")
                admin = Admin(ID, username, password, email, sdt)
                list_admin.append(admin)
    return list_admin


# PLAY / ADD / UPDATE / DELETE A VIDEO
def play_video(playlist):
    print_videos(playlist.list_videos)
    choice = select_in_range("Select a video (1 - " + str(len(playlist.list_videos)) + "): ", 1,
                             len(playlist.list_videos))
    print("Open video " + str(len(playlist.list_videos)) + ": " + playlist.list_videos[choice - 1].chude + " - " +
          playlist.list_videos[choice - 1].link)
    playlist.list_videos[choice - 1].open()


def add_video(playlist):
    print("Enter video name and link:")
    new_video = read_video_from_keyboard()
    playlist.list_videos.append(new_video)
    return playlist


def update_playlist(playlist):
    print("Bạn muốn sửa phần nào của playlist?")
    print("1. Tác giả.")
    print("2. Mô tả.")
    print("3. Đánh giá.")
    choise = select_in_range("Nhập vào phần bạn muốn sửa (1-3): ", 1, 3)
    if choise == 1:
        new_tacgia = input("Nhập vào tên tác giả mới: ")
        playlist.tacgia = new_tacgia
        print("Update sucessfully!")
        return playlist
    if choise == 2:
        new_mota = input("Nhập vào mô tả mới: ")
        playlist.mota = new_mota
        print("Update sucessfully!")
        return playlist
    if choise == 3:
        new_danhgia = input("Nhập vào đánh giá mới: ")
        playlist.danhgia = new_danhgia
        print("Update sucessfully!")
        return playlist


def delete_video(playlist):
    print_videos(playlist.list_videos)
    choice = select_in_range("Nhập video muốn xóa (1-" + str(len(playlist.list_videos)) + "): ", 1,
                             len(playlist.list_videos))
    choice = int(choice)
    del playlist.list_videos[choice - 1]
    print("Đã xóa video thành công!")
    return playlist


# CÁC HÀM PHỤ TRỢ
def show_menu_user():
    print("-----------MAIN MENU-----------")
    print("|   Option 1: Create playlist  |")
    print("|   Option 2: Show playlist    |")
    print("|   Option 3: Play a video     |")
    print("|   Option 4: Add a video      |")
    print("|   Option 5: Update playlist  |")
    print("|   Option 6: Delete video     |")
    print("|   Option 7: Save and Exit    |")
    print("--------------------------------")


def show_menu_admin():
    print("-----------MAIN MENU-----------")
    print("|   Option 1: Show playlist    |")
    print("|   Option 2: Show users       |")
    print("|   Option 3: Delete Playlist  |")
    print("|   Option 4: Ban/Unban User   |")
    print("|   Option 5: Save and Exit    |")
    print("--------------------------------")


def select_in_range(loi_dan, min, max):
    choice = input(loi_dan)
    while (choice.isdigit() == False) or (int(choice) > max) or (int(choice) < min):
        print("Lỗi! Hãy nhập lại!")
        choice = input(loi_dan)
    choice = int(choice)
    return choice


def Sign_up():
    sdt = input("Nhập số điện thoại: ")
    username = input("Nhập vào tên người dùng: ")
    password = input("Nhập vào mật khẩu: ")
    email = input("Nhập vào email: ")
    print("1. Admin")
    print("2. User")
    n = int(input())
    if n == 1:
        list_admin = read_list_admin_from_text()
        n = len(list_admin)
        ID = n + 1
        admin = Admin(ID, username, password, email, sdt)
        print(admin.ID, admin.username)
        Save_Admin(admin)
    if n == 2:
        list_user = read_list_user_from_text()
        n = len(list_user)
        ID = n + 1
        check = "VALID"
        user = User(ID, username, password, email, sdt, check)
        Save_User(user)


def Sign_in():
    username = input("Nhập vào tên người dùng: ")
    password = input("Nhập vào mật khẩu: ")
    print("1. Admin")
    print("2. User")
    choice = int(input())
    list_user = []
    is_authenticated = False
    if choice == 1:
        list_user = read_list_admin_from_text()
        for person in list_user:
            if person.username == username and person.password == password:
                print("Đăng nhập thành công!" + "\n")
                show_options_admin(person)
                is_authenticated = True
                break  # Thoát khỏi vòng lặp nếu đăng nhập thành công
    else:
        list_user = read_list_user_from_text()
        for person in list_user:
            if person.username == username and person.password == password:
                if person.check == "INVALID":
                    is_authenticated = True
                    print("Tài khoản đã bị cấm!")
                    break
                print("Đăng nhập thành công!" + "\n")
                show_options_user(person)
                is_authenticated = True
                break  # Thoát khỏi vòng lặp nếu đăng nhập thành công

    if not is_authenticated:
        print("Tài khoản hoặc mật khẩu sai!" + "\n")

# Các hàm hiện ra
def show():
    print("Chào mừng bạn đến với CP!")
    while True:
        print("0. Exit")
        print("1. Đăng nhập")
        print("2. Đăng ký")
        choice = select_in_range("Select an option (0-2): ", 0, 2)
        if choice == 1:
            Sign_in()
        elif choice == 2:
            Sign_up()
            print("Created successfully!")
        elif choice == 0:
            break


def show_options_admin(admin):
    check1 = False
    check2 = False
    try:
        list_playlist = read_playlist_from_text()
        if not list_playlist:
            check1 = False
        else:
            check1 = True
        list_user = read_list_user_from_text()
        if not list_user:
            check2 = False
        else:
            check2 = True
    except FileNotFoundError:
        print("Chưa có dữ liệu!")
    while True:
        show_menu_admin()
        choice = select_in_range("Select an option (1-5): ", 1, 5)
        if choice == 1:
            list_playlist = read_playlist_from_text()
            if not list_playlist:
                check1 = False
            else:
                check1 = True
            if check1:
                sorted_data = sorted(list_playlist, key=lambda x: x.ID)
                i = 1
                for data in list_playlist:
                    print("Playlist:" + str(i))
                    print_playlist_to_monitor(data)
                    i += 1
            else:
                print("Chưa có dữ liệu")
            input("Press Enter to continue!")
        elif choice == 2:
            if check2:
                list_user = read_list_user_from_text()
                sorted_data = sorted(list_user, key=lambda x: x.ID)
                i = 1
                for data in list_user:
                    print("User:" + str(i))
                    print_user_to_monitor(data)
                    i += 1
            else:
                print("Chưa có dữ liệu")
            input("Press Enter to continue!")
        elif choice == 3:
            list_playlist = read_playlist_from_text()
            if not list_playlist:
                check1 = False
            else:
                check1 = True
            if check1:
                print("You want to delete a playlist! Are you sure ?")
                quantity = len(list_playlist)
                sorted_data = sorted(list_playlist, key=lambda x: x.ID)
                i = 1
                print("LIST PLATYLIST")
                for data in list_playlist:
                    print("Playlist:" + str(i))
                    print_playlist_to_monitor(data)
                    i += 1
                choice = int(input("Chọn 1 id PLAYLIST: "))
                ktra1 = False
                for data in list_playlist:
                    if str(choice) == data.ID:
                        list_playlist.remove(data)
                        delete_playlist_from_text(data)
                        print("Đã xóa thành công!")
                        ktra1 = True
                if ktra1 == False:
                    print("Không tìm thấy playlist này!")
            else:
                print("Chưa có dữ liệu")
            input("Press Enter to continue!")
        elif choice == 4:
            if check2:
                list_user = read_list_user_from_text()
                print("Choosing user want Ban/Unban !")
                quantity = len(list_user)
                sorted_data = sorted(list_user, key=lambda x: x.ID)
                i = 1
                print("LIST USER")
                for data in list_user:
                    print("User:" + str(i))
                    print_user_to_monitor(data)
                    i += 1
                choice = input("Chọn 1 id user: ")
                ktra2 = False
                for data in list_user:
                    if str(choice) == data.ID and data.check == "VALID":
                        ban_user(data)
                        ktra2 = True
                    elif str(choice) == data.ID and data.check == "INVALID":
                        unban_user(data)
                        ktra2 = True
                if ktra2 == False:
                    print("Không tìm thấy user này!")
            else:
                print("Chưa có dữ liệu")
            input("Press Enter to continue!")
        else:
            break


def show_options_user(user):
    check = False
    list_playlist = []
    try:
        list_playlist = read_playlist_from_text()
        for playlist in list_playlist:
            if user.ID == playlist.ID:
                check = True
    except FileNotFoundError:
        print("Chưa có dữ liệu!")
    while True:
        show_menu_user()
        choice = select_in_range("Select an option (1-7): ", 1, 7)
        if choice == 1:
            playlist = read_playlist_from_keyboard(user)
            write_playlist_to_text(playlist, user, check)
            list_playlist = read_playlist_from_text()
            check = True
            input("Press Enter to continue!")
        elif choice == 2:
            if check:
                for data in list_playlist:
                    if user.ID == data.ID:
                        print_playlist_to_monitor(data)
            else:
                print("Chưa có dữ liệu cũ! Bạn cần Save để có dữ liệu!")
            input("Press Enter to continue!")
        elif choice == 3:
            if check:
                for data in list_playlist:
                    if user.ID == data.ID:
                        play_video(data)
            else:
                print("Chưa có dữ liệu cũ! Bạn cần Save để có dữ liệu!")
            input("Press Enter to continue!")
        elif choice == 4:
            if check:
                for data in list_playlist:
                    if user.ID == data.ID:
                        data = add_video(data)
            else:
                print("Chưa có dữ liệu cũ! Bạn cần Save để có dữ liệu!")
            input("Press Enter to continue!")
        elif choice == 5:
            if check:
                for data in list_playlist:
                    if user.ID == data.ID:
                        data = update_playlist(data)
            else:
                print("Chưa có dữ liệu cũ! Bạn cần Save để có dữ liệu!")
            input("Press Enter to continue!")
        elif choice == 6:
            if check:
                for data in list_playlist:
                    if user.ID == data.ID:
                        data = delete_video(data)
            else:
                print("Chưa có dữ liệu cũ! Bạn cần Save để có dữ liệu!")
            input("Press Enter to continue!")
        else:
            if check:
                for data in list_playlist:
                    if user.ID == data.ID:
                        write_playlist_to_text(data, user, check)
            break
        # HÀM MAIN CỦA CHƯƠNG TRÌNH


def main():
    try:
        playlist = read_playlist_from_text()
        if not playlist:  # Kiểm tra nếu dữ liệu trống
            print("Dữ liệu trong file trống!")
        else:
            print("Đã đọc dữ liệu cũ!")
    except FileNotFoundError:
        print("Chưa có dữ liệu!")
    show()


# main()
