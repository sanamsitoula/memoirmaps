# Memoir Maps ProGuard / R8 Rules
-keepattributes *Annotation*,Signature,InnerClasses,EnclosingMethod
-keepclassmembers class com.memoirmaps.app.data.** { *; }
-keep class com.memoirmaps.app.data.** { *; }

# Strip debug/verbose logs in production release builds
-assumenosideeffects class android.util.Log {
    public static boolean isLoggable(java.lang.String, int);
    public static int v(...);
    public static int d(...);
    public static int i(...);
}
