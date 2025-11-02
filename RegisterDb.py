from supabase import create_client, Client
from Register import Register

class myDatabase:
    def __init__(self):
        url = "https://vjpznhqiveluczkpjfzh.supabase.co"
        key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InZqcHpuaHFpdmVsdWN6a3BqZnpoIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjIwNzI0MDYsImV4cCI6MjA3NzY0ODQwNn0.CMDN90LmaCikEkovzQEikz71hJsJGKP3JKZnfoZN_F4"
        self.supabase: Client = create_client(url, key)

    # ---------- Save Data ----------
    def saveData(self, regobj):
        self.supabase.table("accounts").insert({
            "regnumber": regobj.regnumber,
            "firstname": regobj.firstname,
            "lastname": regobj.lastname,
            "password": regobj.password,
            "accbal": float(regobj.accbal)
        }).execute()

    # ---------- Fetch User by Username ----------
    def fetchUserByUsername(self, username):
        res = self.supabase.table("accounts").select("*").eq("lastname", username).execute()
        return res.data[0] if res.data else None

    # ---------- Fetch User by Reg Number ----------
    def fetchUserByRegNo(self, regnumber):
        res = self.supabase.table("accounts").select("*").eq("regnumber", regnumber).execute()
        return res.data[0] if res.data else None

    # ---------- Fetch All Users ----------
    def fetchAllUsers(self):
        res = self.supabase.table("accounts").select("*").execute()
        print("Fetched:", res.data)
        return res.data

    # ---------- Update User ----------
    def updateUser(self, regnumber, firstname, lastname, accbal):
        self.supabase.table("accounts").update({
            "firstname": firstname,
            "lastname": lastname,
            "accbal": float(accbal)
        }).eq("regnumber", regnumber).execute()

    # ---------- Delete User ----------
    def deleteUser(self, regnumber):
        self.supabase.table("accounts").delete().eq("regnumber", regnumber).execute()

    # ---------- Balance ----------
    def getBalance(self, regnumber):
        res = self.supabase.table("accounts").select("accbal").eq("regnumber", regnumber).execute()
        return res.data[0]["accbal"] if res.data else 0.0

    def updateBalance(self, regnumber, new_balance):
        self.supabase.table("accounts").update({"accbal": float(new_balance)}).eq("regnumber", regnumber).execute()

    # ---------- Recharges ----------
    def addRecharge(self, reg, operator, mobile, amount):
        self.supabase.table("recharges").insert({
            "regnumber": reg,
            "operator": operator,
            "mobile": mobile,
            "amount": float(amount)
        }).execute()

    def getRecharges(self, regnumber):
        res = self.supabase.table("recharges").select("*").eq("regnumber", regnumber).execute()
        return res.data

    # ---------- Transactions ----------
    def addTransaction(self, reg, ttype, amount):
        self.supabase.table("transactions").insert({
            "regnumber": reg,
            "type": ttype,
            "amount": float(amount)
        }).execute()

    def getTransactions(self, regnumber):
        res = self.supabase.table("transactions").select("*").eq("regnumber", regnumber).order("date", desc=True).execute()
        return res.data
