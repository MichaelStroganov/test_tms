df_res = pd.DataFrame({
    'device_type': ['ios', 'android', 'PC'],
    '1sigma': [ios_first_sigma, android_first_sigma, PC_first_sigma],
    '2sigma': [ios_second_sigma, android_second_sigma, PC_second_sigma],
    '3sigma': [ios_therd_sigma, android_therd_sigma, PC_therd_sigma],
    'diff1sigma': [diff_sigma_1_ios, diff_sigma_1_android, diff_sigma_1_PC],
    'diff2sigma': [diff_sigma_2_ios, diff_sigma_2_android, diff_sigma_2_PC],
    'diff3sigma': [diff_sigma_3_ios, diff_sigma_3_android, diff_sigma_3_PC]
})
print(df_res)
