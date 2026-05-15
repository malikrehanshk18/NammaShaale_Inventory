package com.nammashaale.inventory.di

import android.content.Context
import androidx.room.Room
import com.nammashaale.inventory.database.AppDatabase
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.android.qualifiers.ApplicationContext
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
object AppModule {

    @Provides
    @Singleton
    fun provideDatabase(@ApplicationContext context: Context): AppDatabase {
        return Room.databaseBuilder(
            context,
            AppDatabase::class.java,
            "namma_shaale_db"
        ).build()
    }

    @Provides
    fun provideUserDao(db: AppDatabase) = db.userDao()

    @Provides
    fun provideInventoryDao(db: AppDatabase) = db.inventoryDao()

    @Provides
    fun provideTransactionDao(db: AppDatabase) = db.transactionDao()
}
