package com.nammashaale.inventory.repository

import com.nammashaale.inventory.data.model.InventoryItem
import com.nammashaale.inventory.data.model.StockTransaction
import com.nammashaale.inventory.database.InventoryDao
import com.nammashaale.inventory.database.TransactionDao
import kotlinx.coroutines.flow.Flow
import javax.inject.Inject

class InventoryRepository @Inject constructor(
    private val inventoryDao: InventoryDao,
    private val transactionDao: TransactionDao
) {
    fun getAllItems(): Flow<List<InventoryItem>> = inventoryDao.getAllItems()
    
    fun searchItems(query: String): Flow<List<InventoryItem>> = inventoryDao.searchItems(query)
    
    suspend fun getItemById(id: Int): InventoryItem? = inventoryDao.getItemById(id)
    
    suspend fun addItem(item: InventoryItem) {
        inventoryDao.insertItem(item)
    }
    
    suspend fun updateItem(item: InventoryItem) {
        inventoryDao.updateItem(item)
    }
    
    suspend fun deleteItem(item: InventoryItem) {
        inventoryDao.deleteItem(item)
    }
    
    fun getTotalItemsCount() = inventoryDao.getTotalItemsCount()
    fun getTotalStockCount() = inventoryDao.getTotalStockCount()
    fun getLowStockItemsCount() = inventoryDao.getLowStockItemsCount()
    
    // Transactions
    fun getAllTransactions(): Flow<List<StockTransaction>> = transactionDao.getAllTransactions()
    
    suspend fun addTransaction(transaction: StockTransaction) {
        transactionDao.insertTransaction(transaction)
    }
}
