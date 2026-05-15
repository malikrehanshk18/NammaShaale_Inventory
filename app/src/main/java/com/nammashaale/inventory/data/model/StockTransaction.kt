package com.nammashaale.inventory.data.model

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "transactions")
data class StockTransaction(
    @PrimaryKey(autoGenerate = true) val id: Int = 0,
    val itemId: Int,
    val itemName: String,
    val type: String, // "ISSUED" or "RETURNED" or "ADDED"
    val quantity: Int,
    val date: Long,
    val userOrDepartment: String
)
