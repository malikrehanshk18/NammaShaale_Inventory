package com.nammashaale.inventory.database

import androidx.room.Database
import androidx.room.RoomDatabase
import com.nammashaale.inventory.data.model.InventoryItem
import com.nammashaale.inventory.data.model.StockTransaction
import com.nammashaale.inventory.data.model.User

@Database(entities = [User::class, InventoryItem::class, StockTransaction::class], version = 1, exportSchema = false)
abstract class AppDatabase : RoomDatabase() {
    abstract fun userDao(): UserDao
    abstract fun inventoryDao(): InventoryDao
    abstract fun transactionDao(): TransactionDao
}
