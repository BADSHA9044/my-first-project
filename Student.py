from tkinter import*
from tkinter import ttk, messagebox
from PIL import Image,ImageTk
from Student import Student
import subprocess
import sys
import os
import threading
import capture_attendance


class Face_Recognition_system:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1920x1080+0+0")
        self.root.title("Face Recognition System")

    # Banner image
        img=Image.open(r"C:\Users\yadav\OneDrive\Desktop\Face_Recorgination_Attendance_System\images\16.jpg.jpeg")
        img=img.resize((1610,180), Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=1610,height=180)


    # Background image
        img2=Image.open(r"C:\Users\yadav\OneDrive\Desktop\Face_Recorgination_Attendance_System\images\11.jpg.jpg")
        img2=img2.resize((1920,900), Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        bg_img=Label(self.root,image=self.photoimg2)
        bg_img.place(x=0,y=180,width=1920,height=900)


    # Student button
        img3=Image.open(r"C:\Users\yadav\OneDrive\Desktop\Face_Recorgination_Attendance_System\images\12.jpg")
        img3=img3.resize((220,200), Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        b1=Button(bg_img,image=self.photoimg3,command=self.student_details,cursor="hand2")
        b1.place(x=200,y=35,width=220,height=200)

        b1_1=Button(bg_img,text="Student Details",command=self.student_details,cursor="hand2", font=("times new roman",15,"bold"),bg="#8B6BE0",fg="purple")
        b1_1.place(x=200,y=235,width=220,height=30)



    # Face Identification button
        img4=Image.open(r"C:\Users\yadav\OneDrive\Desktop\Face_Recorgination_Attendance_System\images\9.png.png")
        img4=img4.resize((220,200), Image.Resampling.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)

        b2=Button(bg_img,image=self.photoimg4,command=self.run_recognition,cursor="hand2")
        b2.place(x=500,y=35,width=220,height=200)

        b2_1=Button(bg_img,text="Face ID",command=self.run_recognition,cursor="hand2", font=("times new roman",15,"bold"),bg="white",fg="purple")
        b2_1.place(x=500,y=235,width=220,height=30)


    # Atttendance button
        img5=Image.open(r"C:\Users\yadav\OneDrive\Desktop\Face_Recorgination_Attendance_System\images\13.png.png")
        img5=img5.resize((220,200), Image.Resampling.LANCZOS)
        self.photoimg5=ImageTk.PhotoImage(img5)

        b3=Button(bg_img,image=self.photoimg5,command=self.open_attendance_capture,cursor="hand2")
        b3.place(x=800,y=35,width=220,height=200)
        b3_1=Button(bg_img,text="Attendance",command=self.open_attendance_capture,cursor="hand2", font=("times new roman",15,"bold"),bg="#8B6BE0",fg="purple")
        b3_1.place(x=800,y=235,width=220,height=30)
        



    # Help Desk button
        img6=Image.open(r"C:\Users\yadav\OneDrive\Desktop\Face_Recorgination_Attendance_System\images\14.png.png")
        img6=img6.resize((220,200), Image.Resampling.LANCZOS)
        self.photoimg6=ImageTk.PhotoImage(img6)

        b4=Button(bg_img,image=self.photoimg6,cursor="hand2")
        b4.place(x=200,y=405,width=220,height=200)

        b4_1=Button(bg_img,text="Help Desk",cursor="hand2", font=("times new roman",15,"bold"),bg="white",fg="purple")
        b4_1.place(x=200,y=605,width=220,height=30)


    # Train Model button
        img7=Image.open(r"C:\Users\yadav\OneDrive\Desktop\Face_Recorgination_Attendance_System\images\15jpg.jpg")
        img7=img7.resize((220,200), Image.Resampling.LANCZOS)
        self.photoimg7=ImageTk.PhotoImage(img7)
        b5=Button(bg_img,image=self.photoimg7,command=self.train_model,cursor="hand2")
        b5.place(x=500,y=405,width=220,height=200)
        b5_1=Button(bg_img,text="Train Model",command=self.train_model,cursor="hand2", font=("times new roman",15,"bold"),bg="#8462EC",fg="purple")
        b5_1.place(x=500,y=605,width=220,height=30)



    # Face Data button
        img8=Image.open(r"C:\Users\yadav\OneDrive\Desktop\Face_Recorgination_Attendance_System\images\17.jpg.jpg")
        img8=img8.resize((220,200), Image.Resampling.LANCZOS)
        self.photoimg8=ImageTk.PhotoImage(img8)
        b6=Button(bg_img,image=self.photoimg8,command=self.open_face_data_folder,cursor="hand2")
        b6.place(x=800,y=405,width=220,height=200)

        b6_1=Button(bg_img,text="Face Data",command=self.open_face_data_folder,cursor="hand2", font=("times new roman",15,"bold"),bg="#EFEEF1",fg="purple")
        b6_1.place(x=800,y=605,width=220,height=30)


        
     #Settings button    
        img9=Image.open(r"C:\Users\yadav\OneDrive\Desktop\Face_Recorgination_Attendance_System\images\19.jpg.jpg")
        img9=img9.resize((220,200), Image.Resampling.LANCZOS)
        self.photoimg9=ImageTk.PhotoImage(img9)

        b7=Button(bg_img,image=self.photoimg9,cursor="hand2")
        b7.place(x=890,y=300,width=55,height=50)
 

    # Exit button
        img10=Image.open(r"C:\Users\yadav\OneDrive\Desktop\Face_Recorgination_Attendance_System\images\20.jpg.jpg")
        img10=img10.resize((220,200), Image.Resampling.LANCZOS)
        self.photoimg10=ImageTk.PhotoImage(img10)      

        b8=Button(bg_img,image=self.photoimg10,command=self.exit_app,cursor="hand2")
        b8.place(x=960,y=300,width=55,height=50)

#=====================Function Buttons=======================
    def train_model(self):
        """Run the project's train_model.py in a background thread and show result when finished."""
        def _runner():
            try:
                script = os.path.join(os.path.dirname(__file__), 'train_model.py')
                # Run with the same Python executable
                proc = subprocess.run([sys.executable, script], capture_output=True, text=True)
                out = proc.stdout or ""
                err = proc.stderr or ""
                # On success show a concise dialog with a checkmark instead of the long output
                if proc.returncode == 0:
                    self.root.after(0, lambda: self._show_trained_dialog())
                else:
                    # limit output size shown in the error dialog
                    summary = (out + "\n" + err).strip()
                    if len(summary) > 1500:
                        summary = summary[:1500] + "\n...[truncated]"
                    self.root.after(0, lambda: messagebox.showerror("Train Model - Failed", f"Training failed (code {proc.returncode}).\n\nOutput:\n{summary}", parent=self.root))
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Train Error", f"Failed to run training: {e}", parent=self.root))

        threading.Thread(target=_runner, daemon=True).start()

    def exit_app(self):
        """Ask for confirmation and close the application cleanly."""
        try:
            ans = messagebox.askyesno("Exit", "Are you sure you want to exit?", parent=self.root)
        except Exception:
            ans = True
        if not ans:
            return

        try:
            # try a clean shutdown of the Tk event loop
            self.root.quit()
            self.root.destroy()
        except Exception:
            pass
        # ensure process exits
        try:
            os._exit(0)
        except Exception:
            sys.exit(0)

    def run_recognition(self):
        """Launch the recognize.py script in a background thread (starts webcam UI)."""
        def _runner():
            try:
                script = os.path.join(os.path.dirname(__file__), 'recognize.py')
                # run recognition using same python; let it open its own OpenCV windows
                proc = subprocess.run([sys.executable, script])
                if proc.returncode == 0:
                    # short confirmation
                    self.root.after(0, lambda: messagebox.showinfo("Recognition", "Recognition session ended.", parent=self.root))
                else:
                    self.root.after(0, lambda: messagebox.showerror("Recognition", f"Recognition exited with code {proc.returncode}", parent=self.root))
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Recognition Error", f"Failed to run recognition: {e}", parent=self.root))

        threading.Thread(target=_runner, daemon=True).start()

    def student_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window)

    def open_face_data_folder(self):
        """Open the folder where captured face images are stored (images/faces).
        Creates the folder if it doesn't exist and opens it in the system file browser.
        """
        folder = os.path.join(os.path.dirname(__file__), 'images', 'faces')
        if not os.path.exists(folder):
            try:
                os.makedirs(folder, exist_ok=True)
            except Exception as e:
                messagebox.showerror("Open Folder", f"Could not create folder: {e}", parent=self.root)
                return
        try:
            if sys.platform.startswith('win'):
                os.startfile(folder)
                self.root.after(0, lambda: messagebox.showinfo("Open Folder", f"Opened: {folder}", parent=self.root))
            elif sys.platform == 'darwin':
                res = subprocess.run(['open', folder])
                if res.returncode == 0:
                    self.root.after(0, lambda: messagebox.showinfo("Open Folder", f"Opened: {folder}", parent=self.root))
                else:
                    raise RuntimeError(f"open returned {res.returncode}")
            else:
                res = subprocess.run(['xdg-open', folder])
                if res.returncode == 0:
                    self.root.after(0, lambda: messagebox.showinfo("Open Folder", f"Opened: {folder}", parent=self.root))
                else:
                    raise RuntimeError(f"xdg-open returned {res.returncode}")
        except Exception as e:
            print('open_face_data_folder error:', e)
            try:
                messagebox.showerror("Open Folder", f"Could not open folder: {e}", parent=self.root)
            except Exception:
                pass

    def open_attendance_capture(self):
        """Run the attendance capture process in a background thread.

        Uses the local capture_attendance.run_capture function so the camera logic
        runs in-process and can reuse DB helpers. If capture_attendance.run_capture
        raises, show an error dialog.
        """
        def _runner():
            try:
                # define a callback that will be called from the capture thread; schedule UI updates on mainloop
                def _on_result(success, msg):
                    try:
                        if success:
                            self.root.after(0, lambda: messagebox.showinfo("Attendance", msg, parent=self.root))
                        else:
                            self.root.after(0, lambda: messagebox.showwarning("Attendance", msg, parent=self.root))
                    except Exception:
                        # fallback to printing
                        print('on_result UI error')

                # call run_capture and pass the callback
                capture_attendance.run_capture(on_result=_on_result)
            except Exception as e:
                try:
                    self.root.after(0, lambda: messagebox.showerror("Attendance Error", f"Failed to start capture: {e}", parent=self.root))
                except Exception:
                    print('open_attendance_capture error:', e)

        threading.Thread(target=_runner, daemon=True).start()

    def _show_trained_dialog(self):
        """Show a small centered dialog with a green check and 'Data trained' message."""
        dlg = Toplevel(self.root)
        dlg.title("Trained")
        dlg.transient(self.root)
        dlg.resizable(False, False)
        # center the dialog over root
        dlg.update_idletasks()
        w = 300
        h = 140
        x = self.root.winfo_x() + (self.root.winfo_width() - w) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - h) // 2
        dlg.geometry(f"{w}x{h}+{max(x,0)}+{max(y,0)}")

        frm = ttk.Frame(dlg, padding=12)
        frm.pack(fill=BOTH, expand=True)

        # Big green check (unicode) with short message
        lbl_check = ttk.Label(frm, text="\u2714", foreground="#1abc9c", font=("Segoe UI", 40, "bold"))
        lbl_check.pack(pady=(4,0))
        lbl_msg = ttk.Label(frm, text="Data is trained", font=("Segoe UI", 12, "bold"))
        lbl_msg.pack(pady=(4,8))

        btn = ttk.Button(frm, text="OK", command=dlg.destroy)
        btn.pack()

        # make sure dialog is modal
        dlg.grab_set()
        self.root.wait_window(dlg)
        




if __name__ == "__main__":
    root=Tk()
    obj=Face_Recognition_system(root)
    root.mainloop()


