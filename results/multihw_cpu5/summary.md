# Multi-hardware evaluation

Runs: c6g_r1, c6g_r2, c6i_r1, c6i_r2, c7a_r1, c7a_r2, c7g_r1, c7g_r2, c7i_r1, c7i_r2  
Models: deepseek-r1_1.5b, falcon3_1b, gemma2_2b, granite3.1-moe_1b, qwen_1.8b, tinyllama  
Seeds: [42, 43, 44, 45, 46, 47, 48, 49, 50, 51]  
Chance (models): 0.167

## E1 within run (prompt-grouped 5-fold CV)

```
   run feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
c6g_r1       all35     0.997   0.001  0.992  1.000    0.997     599       10
c6g_r1      size21     0.927   0.003  0.907  0.948    0.927     599       10
c6g_r1    timing14     0.975   0.002  0.962  0.987    0.974     599       10
c6g_r1       meta3     0.747   0.005  0.718  0.788    0.749     599       10
c6g_r1  invariant3     0.867   0.003  0.840  0.891    0.867     599       10
c6g_r2       all35     0.990   0.001  0.982  0.997    0.990     598       10
c6g_r2      size21     0.932   0.004  0.906  0.946    0.932     598       10
c6g_r2    timing14     0.968   0.001  0.952  0.980    0.968     598       10
c6g_r2       meta3     0.776   0.004  0.742  0.809    0.775     598       10
c6g_r2  invariant3     0.851   0.004  0.828  0.883    0.850     598       10
c6i_r1       all35     0.998   0.001  0.988  1.000    0.998     599       10
c6i_r1      size21     0.921   0.005  0.900  0.943    0.921     599       10
c6i_r1    timing14     0.963   0.002  0.950  0.978    0.963     599       10
c6i_r1       meta3     0.895   0.005  0.875  0.925    0.895     599       10
c6i_r1  invariant3     0.679   0.003  0.641  0.718    0.678     599       10
c6i_r2       all35     0.993   0.001  0.983  0.998    0.993     599       10
c6i_r2      size21     0.916   0.002  0.886  0.933    0.916     599       10
c6i_r2    timing14     0.957   0.002  0.937  0.972    0.957     599       10
c6i_r2       meta3     0.890   0.004  0.861  0.913    0.891     599       10
c6i_r2  invariant3     0.688   0.004  0.651  0.721    0.690     599       10
c7a_r1       all35     0.998   0.001  0.992  1.000    0.998     599       10
c7a_r1      size21     0.918   0.004  0.900  0.943    0.918     599       10
c7a_r1    timing14     0.992   0.001  0.983  0.998    0.992     599       10
c7a_r1       meta3     0.898   0.003  0.876  0.928    0.899     599       10
c7a_r1  invariant3     0.862   0.004  0.831  0.887    0.861     599       10
c7a_r2       all35     0.999   0.001  0.993  1.000    0.999     599       10
c7a_r2      size21     0.922   0.003  0.900  0.943    0.922     599       10
c7a_r2    timing14     0.990   0.001  0.978  0.995    0.990     599       10
c7a_r2       meta3     0.914   0.004  0.893  0.938    0.914     599       10
c7a_r2  invariant3     0.858   0.003  0.825  0.880    0.858     599       10
c7g_r1       all35     0.994   0.001  0.987  1.000    0.994     598       10
c7g_r1      size21     0.921   0.003  0.900  0.943    0.921     598       10
c7g_r1    timing14     0.987   0.002  0.973  0.993    0.987     598       10
c7g_r1       meta3     0.661   0.002  0.619  0.696    0.658     598       10
c7g_r1  invariant3     0.936   0.002  0.915  0.953    0.936     598       10
c7g_r2       all35     0.986   0.001  0.975  0.993    0.986     599       10
c7g_r2      size21     0.924   0.003  0.902  0.943    0.924     599       10
c7g_r2    timing14     0.973   0.002  0.958  0.985    0.973     599       10
c7g_r2       meta3     0.675   0.003  0.639  0.715    0.677     599       10
c7g_r2  invariant3     0.929   0.002  0.908  0.948    0.928     599       10
c7i_r1       all35     0.997   0.000  0.992  1.000    0.997     600       10
c7i_r1      size21     0.911   0.005  0.885  0.930    0.911     600       10
c7i_r1    timing14     0.979   0.003  0.963  0.987    0.979     600       10
c7i_r1       meta3     0.884   0.003  0.862  0.913    0.884     600       10
c7i_r1  invariant3     0.779   0.004  0.745  0.810    0.778     600       10
c7i_r2       all35     0.998   0.001  0.992  1.000    0.998     598       10
c7i_r2      size21     0.918   0.003  0.893  0.940    0.917     598       10
c7i_r2    timing14     0.951   0.003  0.930  0.965    0.951     598       10
c7i_r2       meta3     0.858   0.005  0.831  0.885    0.858     598       10
c7i_r2  invariant3     0.726   0.005  0.692  0.761    0.724     598       10
```

## E2 same hardware, new session (prompt-disjoint)

```
 hw  train   test feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
c6g c6g_r1 c6g_r2       all35     0.991   0.001  0.983  0.998    0.991     598       10
c6g c6g_r1 c6g_r2      size21     0.910   0.002  0.886  0.931    0.911     598       10
c6g c6g_r1 c6g_r2    timing14     0.970   0.001  0.955  0.983    0.970     598       10
c6g c6g_r1 c6g_r2       meta3     0.753   0.004  0.717  0.786    0.752     598       10
c6g c6g_r1 c6g_r2  invariant3     0.870   0.004  0.848  0.900    0.869     598       10
c6g c6g_r2 c6g_r1       all35     0.996   0.002  0.988  1.000    0.996     599       10
c6g c6g_r2 c6g_r1      size21     0.929   0.004  0.912  0.952    0.929     599       10
c6g c6g_r2 c6g_r1    timing14     0.964   0.002  0.947  0.978    0.964     599       10
c6g c6g_r2 c6g_r1       meta3     0.755   0.004  0.721  0.791    0.755     599       10
c6g c6g_r2 c6g_r1  invariant3     0.887   0.005  0.873  0.922    0.888     599       10
c6i c6i_r1 c6i_r2       all35     0.747   0.011  0.698  0.770    0.738     599       10
c6i c6i_r1 c6i_r2      size21     0.931   0.004  0.910  0.952    0.931     599       10
c6i c6i_r1 c6i_r2    timing14     0.537   0.009  0.499  0.576    0.512     599       10
c6i c6i_r1 c6i_r2       meta3     0.776   0.003  0.743  0.808    0.774     599       10
c6i c6i_r1 c6i_r2  invariant3     0.536   0.005  0.501  0.578    0.522     599       10
c6i c6i_r2 c6i_r1       all35     0.826   0.008  0.790  0.851    0.825     599       10
c6i c6i_r2 c6i_r1      size21     0.925   0.003  0.905  0.947    0.925     599       10
c6i c6i_r2 c6i_r1    timing14     0.607   0.004  0.563  0.639    0.578     599       10
c6i c6i_r2 c6i_r1       meta3     0.823   0.006  0.786  0.848    0.823     599       10
c6i c6i_r2 c6i_r1  invariant3     0.521   0.005  0.482  0.561    0.516     599       10
c7a c7a_r1 c7a_r2       all35     0.997   0.001  0.992  1.000    0.997     599       10
c7a c7a_r1 c7a_r2      size21     0.932   0.003  0.913  0.952    0.932     599       10
c7a c7a_r1 c7a_r2    timing14     0.986   0.002  0.975  0.993    0.986     599       10
c7a c7a_r1 c7a_r2       meta3     0.896   0.005  0.878  0.927    0.897     599       10
c7a c7a_r1 c7a_r2  invariant3     0.625   0.005  0.583  0.661    0.604     599       10
c7a c7a_r2 c7a_r1       all35     0.996   0.002  0.988  1.000    0.996     599       10
c7a c7a_r2 c7a_r1      size21     0.931   0.003  0.918  0.955    0.931     599       10
c7a c7a_r2 c7a_r1    timing14     0.989   0.002  0.977  0.995    0.989     599       10
c7a c7a_r2 c7a_r1       meta3     0.911   0.003  0.886  0.933    0.911     599       10
c7a c7a_r2 c7a_r1  invariant3     0.664   0.007  0.628  0.705    0.660     599       10
c7g c7g_r1 c7g_r2       all35     0.974   0.003  0.963  0.988    0.974     599       10
c7g c7g_r1 c7g_r2      size21     0.922   0.003  0.898  0.940    0.922     599       10
c7g c7g_r1 c7g_r2    timing14     0.958   0.001  0.940  0.973    0.958     599       10
c7g c7g_r1 c7g_r2       meta3     0.672   0.006  0.636  0.710    0.670     599       10
c7g c7g_r1 c7g_r2  invariant3     0.929   0.002  0.908  0.947    0.928     599       10
c7g c7g_r2 c7g_r1       all35     0.982   0.002  0.967  0.990    0.982     598       10
c7g c7g_r2 c7g_r1      size21     0.934   0.004  0.910  0.950    0.934     598       10
c7g c7g_r2 c7g_r1    timing14     0.941   0.002  0.921  0.960    0.939     598       10
c7g c7g_r2 c7g_r1       meta3     0.651   0.006  0.614  0.687    0.655     598       10
c7g c7g_r2 c7g_r1  invariant3     0.936   0.002  0.915  0.953    0.935     598       10
c7i c7i_r1 c7i_r2       all35     0.956   0.003  0.938  0.972    0.954     598       10
c7i c7i_r1 c7i_r2      size21     0.915   0.004  0.888  0.933    0.915     598       10
c7i c7i_r1 c7i_r2    timing14     0.876   0.013  0.858  0.910    0.874     598       10
c7i c7i_r1 c7i_r2       meta3     0.851   0.004  0.819  0.880    0.850     598       10
c7i c7i_r1 c7i_r2  invariant3     0.640   0.005  0.607  0.684    0.638     598       10
c7i c7i_r2 c7i_r1       all35     0.985   0.002  0.977  0.995    0.985     600       10
c7i c7i_r2 c7i_r1      size21     0.929   0.003  0.907  0.947    0.929     600       10
c7i c7i_r2 c7i_r1    timing14     0.885   0.009  0.852  0.905    0.882     600       10
c7i c7i_r2 c7i_r1       meta3     0.890   0.004  0.867  0.913    0.891     600       10
c7i c7i_r2 c7i_r1  invariant3     0.625   0.005  0.592  0.667    0.631     600       10
```

## E3 pairwise hardware transfer

```
train_hw test_hw  prompts feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
     c6g     c6i disjoint       all35     0.188   0.001  0.166  0.210    0.105    1198       10
     c6g     c6i disjoint      size21     0.933   0.001  0.917  0.946    0.932    1198       10
     c6g     c6i disjoint    timing14     0.186   0.000  0.165  0.210    0.101    1198       10
     c6g     c6i disjoint       meta3     0.315   0.002  0.288  0.343    0.240    1198       10
     c6g     c6i disjoint  invariant3     0.338   0.005  0.317  0.374    0.282    1198       10
     c6g     c7a disjoint       all35     0.676   0.001  0.648  0.702    0.586    1198       10
     c6g     c7a disjoint      size21     0.935   0.003  0.919  0.947    0.935    1198       10
     c6g     c7a disjoint    timing14     0.445   0.019  0.416  0.477    0.367    1198       10
     c6g     c7a disjoint       meta3     0.557   0.003  0.526  0.580    0.541    1198       10
     c6g     c7a disjoint  invariant3     0.365   0.002  0.336  0.392    0.303    1198       10
     c6g     c7g disjoint       all35     0.437   0.016  0.401  0.455    0.388    1197       10
     c6g     c7g disjoint      size21     0.937   0.002  0.921  0.948    0.937    1197       10
     c6g     c7g disjoint    timing14     0.217   0.002  0.190  0.237    0.126    1197       10
     c6g     c7g disjoint       meta3     0.534   0.004  0.503  0.561    0.511    1197       10
     c6g     c7g disjoint  invariant3     0.351   0.006  0.320  0.374    0.311    1197       10
     c6g     c7i disjoint       all35     0.186   0.001  0.164  0.208    0.102    1198       10
     c6g     c7i disjoint      size21     0.928   0.002  0.913  0.942    0.928    1198       10
     c6g     c7i disjoint    timing14     0.185   0.000  0.164  0.208    0.101    1198       10
     c6g     c7i disjoint       meta3     0.319   0.004  0.291  0.345    0.236    1198       10
     c6g     c7i disjoint  invariant3     0.330   0.007  0.292  0.347    0.282    1198       10
     c6i     c6g disjoint       all35     0.361   0.000  0.335  0.388    0.248    1197       10
     c6i     c6g disjoint      size21     0.936   0.003  0.918  0.947    0.937    1197       10
     c6i     c6g disjoint    timing14     0.193   0.000  0.168  0.217    0.104    1197       10
     c6i     c6g disjoint       meta3     0.251   0.003  0.228  0.278    0.184    1197       10
     c6i     c6g disjoint  invariant3     0.517   0.009  0.501  0.559    0.523    1197       10
     c6i     c7a disjoint       all35     0.369   0.001  0.341  0.396    0.273    1198       10
     c6i     c7a disjoint      size21     0.930   0.003  0.922  0.950    0.930    1198       10
     c6i     c7a disjoint    timing14     0.197   0.001  0.174  0.220    0.144    1198       10
     c6i     c7a disjoint       meta3     0.375   0.004  0.351  0.405    0.328    1198       10
     c6i     c7a disjoint  invariant3     0.340   0.007  0.319  0.371    0.315    1198       10
     c6i     c7g disjoint       all35     0.362   0.001  0.336  0.388    0.233    1197       10
     c6i     c7g disjoint      size21     0.933   0.002  0.920  0.949    0.933    1197       10
     c6i     c7g disjoint    timing14     0.196   0.000  0.174  0.219    0.109    1197       10
     c6i     c7g disjoint       meta3     0.251   0.003  0.226  0.275    0.193    1197       10
     c6i     c7g disjoint  invariant3     0.392   0.008  0.358  0.416    0.374    1197       10
     c6i     c7i disjoint       all35     0.963   0.001  0.952  0.974    0.962    1198       10
     c6i     c7i disjoint      size21     0.924   0.002  0.912  0.942    0.924    1198       10
     c6i     c7i disjoint    timing14     0.746   0.002  0.720  0.769    0.705    1198       10
     c6i     c7i disjoint       meta3     0.860   0.002  0.840  0.880    0.861    1198       10
     c6i     c7i disjoint  invariant3     0.366   0.006  0.329  0.385    0.356    1198       10
     c7a     c6g disjoint       all35     0.361   0.002  0.331  0.386    0.290    1197       10
     c7a     c6g disjoint      size21     0.932   0.003  0.921  0.949    0.932    1197       10
     c7a     c6g disjoint    timing14     0.329   0.005  0.300  0.355    0.257    1197       10
     c7a     c6g disjoint       meta3     0.428   0.003  0.403  0.459    0.351    1197       10
     c7a     c6g disjoint  invariant3     0.510   0.004  0.492  0.546    0.485    1197       10
     c7a     c6i disjoint       all35     0.353   0.013  0.320  0.373    0.307    1198       10
     c7a     c6i disjoint      size21     0.933   0.002  0.918  0.947    0.933    1198       10
     c7a     c6i disjoint    timing14     0.231   0.002  0.206  0.256    0.166    1198       10
     c7a     c6i disjoint       meta3     0.395   0.003  0.369  0.426    0.353    1198       10
     c7a     c6i disjoint  invariant3     0.268   0.004  0.246  0.296    0.207    1198       10
     c7a     c7g disjoint       all35     0.378   0.002  0.346  0.401    0.312    1197       10
     c7a     c7g disjoint      size21     0.942   0.002  0.928  0.956    0.942    1197       10
     c7a     c7g disjoint    timing14     0.257   0.004  0.236  0.285    0.205    1197       10
     c7a     c7g disjoint       meta3     0.382   0.004  0.353  0.407    0.325    1197       10
     c7a     c7g disjoint  invariant3     0.166   0.004  0.148  0.188    0.108    1197       10
     c7a     c7i disjoint       all35     0.188   0.001  0.167  0.210    0.101    1198       10
     c7a     c7i disjoint      size21     0.926   0.001  0.913  0.942    0.926    1198       10
     c7a     c7i disjoint    timing14     0.188   0.000  0.168  0.212    0.102    1198       10
     c7a     c7i disjoint       meta3     0.337   0.003  0.313  0.367    0.268    1198       10
     c7a     c7i disjoint  invariant3     0.286   0.003  0.260  0.312    0.221    1198       10
     c7g     c6g disjoint       all35     0.818   0.015  0.766  0.812    0.798    1197       10
     c7g     c6g disjoint      size21     0.939   0.002  0.924  0.951    0.939    1197       10
     c7g     c6g disjoint    timing14     0.309   0.003  0.285  0.336    0.196    1197       10
     c7g     c6g disjoint       meta3     0.658   0.003  0.632  0.688    0.653    1197       10
     c7g     c6g disjoint  invariant3     0.391   0.009  0.360  0.415    0.339    1197       10
     c7g     c6i disjoint       all35     0.380   0.003  0.352  0.407    0.273    1198       10
     c7g     c6i disjoint      size21     0.929   0.001  0.914  0.943    0.928    1198       10
     c7g     c6i disjoint    timing14     0.187   0.001  0.165  0.209    0.092    1198       10
     c7g     c6i disjoint       meta3     0.389   0.003  0.364  0.420    0.337    1198       10
     c7g     c6i disjoint  invariant3     0.332   0.002  0.306  0.361    0.262    1198       10
     c7g     c7a disjoint       all35     0.213   0.006  0.184  0.229    0.176    1198       10
     c7g     c7a disjoint      size21     0.937   0.002  0.923  0.948    0.937    1198       10
     c7g     c7a disjoint    timing14     0.027   0.002  0.017  0.033    0.031    1198       10
     c7g     c7a disjoint       meta3     0.540   0.005  0.510  0.563    0.543    1198       10
     c7g     c7a disjoint  invariant3     0.288   0.007  0.260  0.311    0.174    1198       10
     c7g     c7i disjoint       all35     0.376   0.004  0.348  0.403    0.268    1198       10
     c7g     c7i disjoint      size21     0.927   0.002  0.907  0.936    0.927    1198       10
     c7g     c7i disjoint    timing14     0.185   0.000  0.164  0.209    0.090    1198       10
     c7g     c7i disjoint       meta3     0.390   0.003  0.370  0.423    0.324    1198       10
     c7g     c7i disjoint  invariant3     0.408   0.015  0.372  0.429    0.311    1198       10
     c7i     c6g disjoint       all35     0.355   0.007  0.305  0.359    0.223    1197       10
     c7i     c6g disjoint      size21     0.939   0.002  0.926  0.954    0.938    1197       10
     c7i     c6g disjoint    timing14     0.188   0.000  0.164  0.211    0.094    1197       10
     c7i     c6g disjoint       meta3     0.220   0.002  0.195  0.243    0.146    1197       10
     c7i     c6g disjoint  invariant3     0.461   0.016  0.437  0.489    0.395    1197       10
     c7i     c6i disjoint       all35     0.903   0.003  0.884  0.917    0.902    1198       10
     c7i     c6i disjoint      size21     0.929   0.002  0.917  0.944    0.929    1198       10
     c7i     c6i disjoint    timing14     0.619   0.005  0.598  0.653    0.586    1198       10
     c7i     c6i disjoint       meta3     0.865   0.003  0.846  0.885    0.865    1198       10
     c7i     c6i disjoint  invariant3     0.385   0.006  0.364  0.417    0.349    1198       10
     c7i     c7a disjoint       all35     0.353   0.007  0.305  0.359    0.258    1198       10
     c7i     c7a disjoint      size21     0.937   0.002  0.925  0.952    0.937    1198       10
     c7i     c7a disjoint    timing14     0.185   0.001  0.163  0.207    0.142    1198       10
     c7i     c7a disjoint       meta3     0.331   0.004  0.301  0.356    0.293    1198       10
     c7i     c7a disjoint  invariant3     0.361   0.015  0.306  0.360    0.303    1198       10
     c7i     c7g disjoint       all35     0.356   0.006  0.312  0.365    0.224    1197       10
     c7i     c7g disjoint      size21     0.941   0.001  0.927  0.954    0.941    1197       10
     c7i     c7g disjoint    timing14     0.187   0.000  0.165  0.210    0.093    1197       10
     c7i     c7g disjoint       meta3     0.232   0.004  0.207  0.254    0.165    1197       10
     c7i     c7g disjoint  invariant3     0.452   0.006  0.427  0.485    0.387    1197       10
     c6g     c6i   shared       all35     0.188   0.001  0.164  0.209    0.105    1198       10
     c6g     c6i   shared      size21     0.938   0.002  0.930  0.955    0.938    1198       10
     c6g     c6i   shared    timing14     0.186   0.000  0.164  0.208    0.101    1198       10
     c6g     c6i   shared       meta3     0.318   0.003  0.294  0.349    0.244    1198       10
     c6g     c6i   shared  invariant3     0.335   0.006  0.302  0.353    0.282    1198       10
     c6g     c7a   shared       all35     0.677   0.001  0.651  0.704    0.586    1198       10
     c6g     c7a   shared      size21     0.942   0.002  0.930  0.957    0.942    1198       10
     c6g     c7a   shared    timing14     0.436   0.019  0.425  0.484    0.355    1198       10
     c6g     c7a   shared       meta3     0.555   0.005  0.520  0.578    0.538    1198       10
     c6g     c7a   shared  invariant3     0.355   0.003  0.324  0.379    0.293    1198       10
     c6g     c7g   shared       all35     0.442   0.022  0.406  0.463    0.394    1197       10
     c6g     c7g   shared      size21     0.945   0.002  0.932  0.959    0.945    1197       10
     c6g     c7g   shared    timing14     0.216   0.001  0.190  0.236    0.123    1197       10
     c6g     c7g   shared       meta3     0.547   0.007  0.518  0.573    0.524    1197       10
     c6g     c7g   shared  invariant3     0.355   0.008  0.323  0.375    0.315    1197       10
     c6g     c7i   shared       all35     0.185   0.000  0.164  0.207    0.101    1198       10
     c6g     c7i   shared      size21     0.933   0.002  0.918  0.945    0.933    1198       10
     c6g     c7i   shared    timing14     0.185   0.000  0.164  0.207    0.101    1198       10
     c6g     c7i   shared       meta3     0.320   0.006  0.301  0.355    0.237    1198       10
     c6g     c7i   shared  invariant3     0.319   0.016  0.285  0.339    0.277    1198       10
     c6i     c6g   shared       all35     0.361   0.000  0.333  0.387    0.248    1197       10
     c6i     c6g   shared      size21     0.946   0.002  0.936  0.959    0.946    1197       10
     c6i     c6g   shared    timing14     0.195   0.000  0.172  0.217    0.107    1197       10
     c6i     c6g   shared       meta3     0.236   0.005  0.213  0.261    0.165    1197       10
     c6i     c6g   shared  invariant3     0.541   0.017  0.528  0.586    0.547    1197       10
     c6i     c7a   shared       all35     0.369   0.001  0.341  0.396    0.272    1198       10
     c6i     c7a   shared      size21     0.936   0.002  0.922  0.950    0.936    1198       10
     c6i     c7a   shared    timing14     0.199   0.001  0.176  0.221    0.147    1198       10
     c6i     c7a   shared       meta3     0.373   0.008  0.346  0.404    0.326    1198       10
     c6i     c7a   shared  invariant3     0.338   0.008  0.302  0.356    0.313    1198       10
     c6i     c7g   shared       all35     0.363   0.001  0.333  0.389    0.234    1197       10
     c6i     c7g   shared      size21     0.941   0.002  0.930  0.957    0.942    1197       10
     c6i     c7g   shared    timing14     0.195   0.001  0.170  0.216    0.107    1197       10
     c6i     c7g   shared       meta3     0.237   0.005  0.211  0.262    0.173    1197       10
     c6i     c7g   shared  invariant3     0.398   0.013  0.370  0.428    0.377    1197       10
     c6i     c7i   shared       all35     0.963   0.002  0.947  0.970    0.962    1198       10
     c6i     c7i   shared      size21     0.935   0.002  0.922  0.950    0.935    1198       10
     c6i     c7i   shared    timing14     0.750   0.003  0.726  0.776    0.708    1198       10
     c6i     c7i   shared       meta3     0.869   0.002  0.846  0.885    0.869    1198       10
     c6i     c7i   shared  invariant3     0.368   0.009  0.344  0.397    0.354    1198       10
     c7a     c6g   shared       all35     0.361   0.005  0.334  0.386    0.293    1197       10
     c7a     c6g   shared      size21     0.944   0.001  0.933  0.957    0.944    1197       10
     c7a     c6g   shared    timing14     0.329   0.007  0.311  0.362    0.257    1197       10
     c7a     c6g   shared       meta3     0.430   0.006  0.409  0.464    0.352    1197       10
     c7a     c6g   shared  invariant3     0.508   0.006  0.490  0.548    0.482    1197       10
     c7a     c6i   shared       all35     0.357   0.013  0.326  0.381    0.310    1198       10
     c7a     c6i   shared      size21     0.938   0.001  0.924  0.952    0.937    1198       10
     c7a     c6i   shared    timing14     0.233   0.003  0.213  0.263    0.169    1198       10
     c7a     c6i   shared       meta3     0.391   0.006  0.358  0.412    0.347    1198       10
     c7a     c6i   shared  invariant3     0.261   0.006  0.239  0.288    0.200    1198       10
     c7a     c7g   shared       all35     0.379   0.002  0.351  0.408    0.312    1197       10
     c7a     c7g   shared      size21     0.945   0.002  0.930  0.955    0.945    1197       10
     c7a     c7g   shared    timing14     0.259   0.004  0.230  0.281    0.208    1197       10
     c7a     c7g   shared       meta3     0.372   0.008  0.340  0.398    0.315    1197       10
     c7a     c7g   shared  invariant3     0.158   0.004  0.136  0.175    0.105    1197       10
     c7a     c7i   shared       all35     0.189   0.001  0.167  0.210    0.102    1198       10
     c7a     c7i   shared      size21     0.933   0.002  0.922  0.949    0.933    1198       10
     c7a     c7i   shared    timing14     0.190   0.001  0.169  0.212    0.104    1198       10
     c7a     c7i   shared       meta3     0.334   0.006  0.307  0.361    0.268    1198       10
     c7a     c7i   shared  invariant3     0.277   0.005  0.254  0.307    0.212    1198       10
     c7g     c6g   shared       all35     0.816   0.032  0.754  0.802    0.784    1197       10
     c7g     c6g   shared      size21     0.949   0.001  0.937  0.961    0.949    1197       10
     c7g     c6g   shared    timing14     0.318   0.004  0.296  0.348    0.200    1197       10
     c7g     c6g   shared       meta3     0.682   0.004  0.652  0.708    0.677    1197       10
     c7g     c6g   shared  invariant3     0.396   0.009  0.350  0.406    0.344    1197       10
     c7g     c6i   shared       all35     0.382   0.007  0.351  0.406    0.275    1198       10
     c7g     c6i   shared      size21     0.937   0.002  0.924  0.950    0.937    1198       10
     c7g     c6i   shared    timing14     0.186   0.001  0.166  0.210    0.089    1198       10
     c7g     c6i   shared       meta3     0.399   0.006  0.382  0.436    0.347    1198       10
     c7g     c6i   shared  invariant3     0.332   0.004  0.299  0.351    0.262    1198       10
     c7g     c7a   shared       all35     0.210   0.007  0.184  0.231    0.173    1198       10
     c7g     c7a   shared      size21     0.946   0.002  0.931  0.957    0.947    1198       10
     c7g     c7a   shared    timing14     0.026   0.001  0.018  0.038    0.028    1198       10
     c7g     c7a   shared       meta3     0.545   0.007  0.508  0.565    0.550    1198       10
     c7g     c7a   shared  invariant3     0.290   0.005  0.256  0.309    0.178    1198       10
     c7g     c7i   shared       all35     0.376   0.005  0.346  0.402    0.268    1198       10
     c7g     c7i   shared      size21     0.931   0.002  0.920  0.947    0.931    1198       10
     c7g     c7i   shared    timing14     0.185   0.000  0.164  0.209    0.090    1198       10
     c7g     c7i   shared       meta3     0.397   0.004  0.375  0.428    0.330    1198       10
     c7g     c7i   shared  invariant3     0.401   0.013  0.357  0.411    0.303    1198       10
     c7i     c6g   shared       all35     0.358   0.000  0.331  0.383    0.226    1197       10
     c7i     c6g   shared      size21     0.944   0.002  0.931  0.957    0.944    1197       10
     c7i     c6g   shared    timing14     0.188   0.000  0.167  0.211    0.094    1197       10
     c7i     c6g   shared       meta3     0.218   0.003  0.201  0.251    0.143    1197       10
     c7i     c6g   shared  invariant3     0.448   0.023  0.429  0.485    0.381    1197       10
     c7i     c6i   shared       all35     0.901   0.003  0.882  0.916    0.900    1198       10
     c7i     c6i   shared      size21     0.933   0.001  0.919  0.947    0.933    1198       10
     c7i     c6i   shared    timing14     0.615   0.007  0.588  0.640    0.582    1198       10
     c7i     c6i   shared       meta3     0.876   0.005  0.851  0.889    0.877    1198       10
     c7i     c6i   shared  invariant3     0.390   0.008  0.364  0.417    0.352    1198       10
     c7i     c7a   shared       all35     0.356   0.002  0.328  0.381    0.260    1198       10
     c7i     c7a   shared      size21     0.947   0.002  0.933  0.960    0.947    1198       10
     c7i     c7a   shared    timing14     0.187   0.001  0.166  0.208    0.145    1198       10
     c7i     c7a   shared       meta3     0.330   0.007  0.302  0.356    0.293    1198       10
     c7i     c7a   shared  invariant3     0.378   0.034  0.332  0.386    0.309    1198       10
     c7i     c7g   shared       all35     0.359   0.000  0.331  0.388    0.226    1197       10
     c7i     c7g   shared      size21     0.946   0.001  0.931  0.957    0.946    1197       10
     c7i     c7g   shared    timing14     0.186   0.000  0.164  0.208    0.092    1197       10
     c7i     c7g   shared       meta3     0.226   0.004  0.211  0.261    0.158    1197       10
     c7i     c7g   shared  invariant3     0.446   0.007  0.419  0.473    0.382    1197       10
```

## E4 leave-one-hardware-out

```
held_out  prompts feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
     c6g disjoint       all35     0.693   0.006  0.662  0.716    0.646    1197       10
     c6g disjoint      size21     0.954   0.001  0.939  0.964    0.954    1197       10
     c6g disjoint    timing14     0.321   0.004  0.294  0.347    0.237    1197       10
     c6g disjoint       meta3     0.501   0.004  0.472  0.529    0.446    1197       10
     c6g disjoint  invariant3     0.399   0.003  0.367  0.425    0.384    1197       10
     c6i disjoint       all35     0.945   0.003  0.930  0.956    0.946    1198       10
     c6i disjoint      size21     0.944   0.002  0.932  0.957    0.943    1198       10
     c6i disjoint    timing14     0.392   0.005  0.356  0.412    0.384    1198       10
     c6i disjoint       meta3     0.656   0.003  0.629  0.683    0.658    1198       10
     c6i disjoint  invariant3     0.409   0.004  0.382  0.438    0.387    1198       10
     c7a disjoint       all35     0.608   0.010  0.567  0.621    0.598    1198       10
     c7a disjoint      size21     0.949   0.001  0.937  0.962    0.949    1198       10
     c7a disjoint    timing14     0.032   0.002  0.022  0.041    0.029    1198       10
     c7a disjoint       meta3     0.546   0.004  0.519  0.576    0.532    1198       10
     c7a disjoint  invariant3     0.341   0.002  0.314  0.365    0.253    1198       10
     c7g disjoint       all35     0.684   0.002  0.662  0.713    0.623    1197       10
     c7g disjoint      size21     0.954   0.002  0.942  0.966    0.954    1197       10
     c7g disjoint    timing14     0.198   0.001  0.177  0.221    0.107    1197       10
     c7g disjoint       meta3     0.528   0.003  0.502  0.557    0.485    1197       10
     c7g disjoint  invariant3     0.291   0.006  0.267  0.317    0.282    1197       10
     c7i disjoint       all35     0.960   0.002  0.950  0.972    0.961    1198       10
     c7i disjoint      size21     0.939   0.002  0.923  0.950    0.939    1198       10
     c7i disjoint    timing14     0.727   0.003  0.696  0.749    0.692    1198       10
     c7i disjoint       meta3     0.654   0.004  0.629  0.682    0.653    1198       10
     c7i disjoint  invariant3     0.396   0.007  0.379  0.434    0.395    1198       10
     c6g   shared       all35     0.691   0.012  0.676  0.729    0.643    1197       10
     c6g   shared      size21     0.959   0.001  0.952  0.972    0.959    1197       10
     c6g   shared    timing14     0.329   0.011  0.288  0.341    0.244    1197       10
     c6g   shared       meta3     0.508   0.007  0.485  0.541    0.453    1197       10
     c6g   shared  invariant3     0.403   0.005  0.378  0.433    0.387    1197       10
     c6i   shared       all35     0.948   0.004  0.929  0.957    0.949    1198       10
     c6i   shared      size21     0.952   0.002  0.942  0.965    0.952    1198       10
     c6i   shared    timing14     0.389   0.005  0.357  0.409    0.383    1198       10
     c6i   shared       meta3     0.664   0.004  0.636  0.688    0.664    1198       10
     c6i   shared  invariant3     0.414   0.006  0.380  0.432    0.391    1198       10
     c7a   shared       all35     0.606   0.013  0.576  0.628    0.595    1198       10
     c7a   shared      size21     0.957   0.002  0.946  0.969    0.957    1198       10
     c7a   shared    timing14     0.033   0.002  0.021  0.041    0.029    1198       10
     c7a   shared       meta3     0.561   0.006  0.543  0.601    0.544    1198       10
     c7a   shared  invariant3     0.336   0.003  0.316  0.368    0.247    1198       10
     c7g   shared       all35     0.684   0.004  0.653  0.708    0.624    1197       10
     c7g   shared      size21     0.959   0.002  0.947  0.972    0.959    1197       10
     c7g   shared    timing14     0.198   0.002  0.177  0.221    0.107    1197       10
     c7g   shared       meta3     0.530   0.004  0.503  0.560    0.487    1197       10
     c7g   shared  invariant3     0.286   0.006  0.263  0.313    0.272    1197       10
     c7i   shared       all35     0.964   0.002  0.956  0.975    0.964    1198       10
     c7i   shared      size21     0.944   0.002  0.934  0.958    0.944    1198       10
     c7i   shared    timing14     0.731   0.004  0.702  0.754    0.694    1198       10
     c7i   shared       meta3     0.658   0.004  0.629  0.684    0.656    1198       10
     c7i   shared  invariant3     0.395   0.015  0.374  0.429    0.394    1198       10
```

## E5 LOHO accuracy vs number of training hardware types (prompt-disjoint)

```
feature_set  n_train_hw  mean   std  count
      all35           1 0.422 0.228     20
      all35           2 0.570 0.227     30
      all35           3 0.661 0.221     20
      all35           4 0.775 0.167      5
 invariant3           1 0.364 0.085     20
 invariant3           2 0.362 0.079     30
 invariant3           3 0.358 0.071     20
 invariant3           4 0.368 0.052      5
      meta3           1 0.432 0.187     20
      meta3           2 0.485 0.169     30
      meta3           3 0.538 0.126     20
      meta3           4 0.578 0.074      5
     size21           1 0.934 0.005     20
     size21           2 0.943 0.007     30
     size21           3 0.946 0.007     20
     size21           4 0.948 0.007      5
   timing14           1 0.263 0.166     20
   timing14           2 0.296 0.187     30
   timing14           3 0.318 0.216     20
   timing14           4 0.331 0.257      5
```

## E7 hardware probe (label = hardware type)

```
feature_set            mode  acc_mean  chance
      all35 cross-replicate     0.783   0.200
     size21 cross-replicate     0.199   0.200
   timing14 cross-replicate     0.751   0.200
      meta3 cross-replicate     0.490   0.200
 invariant3 cross-replicate     0.692   0.200
```

## E8 LOHO after unlabelled per-run calibration (prompt-disjoint)

```
calibration held_out feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
     zscore      c6g       all35     0.919   0.001  0.904  0.936    0.914    1197       10
     zscore      c6g    timing14     0.749   0.009  0.721  0.769    0.736    1197       10
     zscore      c6i       all35     0.997   0.001  0.992  0.999    0.997    1198       10
     zscore      c6i    timing14     0.869   0.003  0.852  0.891    0.863    1198       10
     zscore      c7a       all35     1.000   0.001  0.996  1.000    1.000    1198       10
     zscore      c7a    timing14     0.860   0.002  0.843  0.881    0.832    1198       10
     zscore      c7g       all35     0.884   0.005  0.871  0.906    0.875    1197       10
     zscore      c7g    timing14     0.552   0.011  0.515  0.572    0.508    1197       10
     zscore      c7i       all35     0.998   0.001  0.994  1.000    0.998    1198       10
     zscore      c7i    timing14     0.759   0.004  0.733  0.780    0.753    1198       10
 median_ipt      c6g       all35     0.855   0.002  0.831  0.871    0.828    1197       10
 median_ipt      c6g    timing14     0.650   0.003  0.620  0.678    0.639    1197       10
 median_ipt      c6i       all35     0.999   0.001  0.997  1.000    0.999    1198       10
 median_ipt      c6i    timing14     0.702   0.001  0.674  0.725    0.667    1198       10
 median_ipt      c7a       all35     0.851   0.001  0.832  0.871    0.812    1198       10
 median_ipt      c7a    timing14     0.694   0.004  0.667  0.722    0.673    1198       10
 median_ipt      c7g       all35     0.829   0.010  0.810  0.848    0.795    1197       10
 median_ipt      c7g    timing14     0.629   0.010  0.600  0.654    0.566    1197       10
 median_ipt      c7i       all35     0.921   0.004  0.914  0.942    0.919    1198       10
 median_ipt      c7i    timing14     0.647   0.004  0.622  0.677    0.615    1198       10
```
