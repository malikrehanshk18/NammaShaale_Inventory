package com.nammashaale.inventory.database

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.Query
import com.nammashaale.inventory.data.model.StockTransaction
import kotlinx.coroutines.flow.Flow

@Dao
interface TransactionDao {
    @Query("SELECT * FROM transactions ORDER BY date DESC")
    fun getAllTransactions(): Flow<List<StockTransaction>>

    @Insert
    suspend fun insertTransaction(transaction: StockTransaction)
}
